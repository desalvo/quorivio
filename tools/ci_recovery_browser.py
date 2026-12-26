"""Real React client, loopback-only proxy, two disposable backends."""
import asyncio
import json
import os
import time

from playwright.async_api import async_playwright, expect


async def copy_stream(source, target):
    while chunk := await source.read(65536):
        target.write(chunk)
        await target.drain()


class LocalRoute:
    """Hold the browser URL constant across a brief outage and backend change."""
    def __init__(self):
        self.resume_at = 0
        self.refused = 0
        self.failovers = 0

    async def accept(self, reader, writer):
        upstream = None
        tasks = []
        try:
            if time.monotonic() < self.resume_at:
                self.refused += 1
                return
            try:
                peer, upstream = await asyncio.open_connection('127.0.0.1', 18081)
            except ConnectionRefusedError:
                peer, upstream = await asyncio.open_connection('127.0.0.1', 18082)
                self.failovers += 1
            tasks = [asyncio.create_task(copy_stream(reader, upstream)),
                     asyncio.create_task(copy_stream(peer, writer))]
            await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        finally:
            writer.close()
            if upstream:
                upstream.close()
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)


async def recover(primary, front, origin_a, origin_b, headers, email, password):
    from ci_browser_participant import prepare
    route = LocalRoute()
    _, sid, code, secret, first = await asyncio.to_thread(prepare)
    url = '/api/sessions/' + sid
    async with await asyncio.start_server(route.accept, '127.0.0.1', 18080), async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.getenv('QUORIVIO_CHROMIUM_PATH'),
                                           headless=True, args=['--no-sandbox'])
        try:
            context = await browser.new_context(locale='it-IT', extra_http_headers=headers)
            admin = await pw.request.new_context(extra_http_headers=headers)
            assert (await admin.post(origin_a + '/api/auth/login',
                                     data=dict(email=email, password=password))).ok
            assert (await context.request.post(origin_a + '/api/join/' + code,
                                               data={'pseudonym':'QA browser'})).ok
            page = await context.new_page()
            frames = asyncio.Queue()
            def watch(ws):
                def received(raw):
                    msg = json.loads(raw)
                    if msg.get('type') == 'snapshot':
                        frames.put_nowait(msg['data'])
                ws.on('framereceived', received)
            async def wait_for_activity(aid):
                while True:
                    data = await frames.get()
                    assert data['session']['id'] == sid
                    assert 'participants' not in data and 'connected_participants' not in data
                    if data['session'].get('current_activity_id') == aid:
                        return
            page.on('websocket', watch)
            await page.goto(front + '/join/' + secret, wait_until='domcontentloaded')
            await page.get_by_role('button', name='Ho capito').click(timeout=15000)
            await expect(page.get_by_role('heading', name='CI browser poll')).to_be_visible(timeout=15000)
            await asyncio.wait_for(wait_for_activity(first), 15)
            original = await page.evaluate('performance.timeOrigin')
            t = time.monotonic()
            route.resume_at = t + 2.2
            primary.kill()
            await asyncio.to_thread(primary.wait, 10)
            # Change slides while the browser is disconnected. It must receive
            # the new activity from B without a reload or explicit online event.
            created = await admin.post(origin_b + url + '/activities', data={
                'type':'poll', 'title':'After recovery', 'options':[
                    {'id':'yes','label':'Yes'}, {'id':'no','label':'No'}]})
            assert created.ok
            second = (await created.json())['id']
            assert (await admin.post(origin_b + url + '/activities/' + second + '/open', data={})).ok
            await asyncio.wait_for(wait_for_activity(second), 40)
            await expect(page.get_by_role('heading', name='After recovery')).to_be_visible(timeout=10000)
            elapsed = round(1000 * (time.monotonic() - t), 1)
            assert route.failovers > 0 and elapsed >= 2200
            assert await page.evaluate('performance.timeOrigin') == original
            assert (await (await context.request.get(front + '/api/join/' + code + '/participation')).json())['joined']
            await admin.dispose()
            return dict(browser=browser.version, outage_ms=2200, refused=route.refused,
                        recovered_ms=elapsed, same_page=True, new_activity_visible=True, joined=True)
        finally:
            await browser.close()
