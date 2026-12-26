"""Disposable 500-client crash/retry and Chromium recovery lab, never a remote target.

Run after npm run build. PG_BIN points to a local PostgreSQL 18 server bin
directory. Without PG_BIN, use the same local Docker image as the CI service.
"""
import argparse
import asyncio
import contextlib
import json
import os
from pathlib import Path
import secrets
import socket
import statistics
import subprocess
import sys
import traceback
import tempfile
import time
import urllib.request

import aiohttp

ROOT = Path(__file__).resolve().parents[1]
A, B = 'http://127.0.0.1:18081', 'http://127.0.0.1:18082'
FRONT = 'http://127.0.0.1:18080'
email = 'qa@example.invalid'
pw, new, token, secret = [secrets.token_hex(32) for i in range(4)]
HEADERS = {'X-Quorivio-Load-Token': token}


async def api(client, origin, method, route, body=None, status=200):
    assert origin in (A, B)
    async with client.request(method, origin + route, json=body, headers=HEADERS,
                              allow_redirects=False) as response:
        if response.status != status:
            raise RuntimeError(f'{method}: expected {status}, got {response.status}')
        return await response.json()


def ws_url(origin, sid):
    return origin.replace('http:', 'ws:') + '/live?session=' + sid


def ms(start):
    return round(1000*(time.monotonic()-start),1)

def stats(t):
    return dict(n=len(t),p50_ms=round(statistics.median(t),1),p95_ms=sorted(t)[(95*len(t)-1)//100],max_ms=max(t))

def launch(stack, env, port):
    proc=subprocess.Popen(['node','apps/api/dist/server.js'],env={**env,'PORT':str(port)})
    stack.callback(proc.wait,timeout=20)
    stack.callback(proc.terminate)
    for _ in range(200):
        assert proc.poll() is None
        try:
            if urllib.request.urlopen(f'http://127.0.0.1:{port}/api/health/ready',timeout=2).status==200:
                return proc
        except OSError:time.sleep(.12)
    raise RuntimeError('API not ready')

async def trial(stack, env, primary, sha):
    n=500
    async with contextlib.AsyncExitStack() as pool:
        async def open_client():
            return await pool.enter_async_context(aiohttp.ClientSession(cookie_jar=aiohttp.CookieJar(unsafe=True),timeout=aiohttp.ClientTimeout(total=35)))
        admin=await open_client()
        people=[await open_client() for i in range(n)]
        await api(admin,A,'POST','/api/auth/login',dict(email=email,password=new))
        s=await api(admin,A,'POST','/api/sessions',dict(title='QA recovery'),201)
        sid=s['id']
        session='/api/sessions/'+sid
        join='/api/join/'+s['join_code']
        poll=await api(admin,A,'POST',session+'/activities',dict(title='QA poll',type='poll',
            options=[dict(id='yes',label='Yes'),dict(id='no',label='No')]),201)
        aid=poll['id']
        await api(admin,A,'POST',session+'/status',dict(status='active'))
        await api(admin,A,'POST',session+'/activities/'+aid+'/open',{})
        report=dict(commit=sha,scope='isolated local API processes, shared PostgreSQL, manual routing, synthetic users',
            participants=n,api_processes=2,concurrency_limit=12)
        semaphore=asyncio.Semaphore(12)
        sockets={}
        tasks={}
        seen=[0]*n
        async def listen(i,ws,first):
            try:
                async for message in ws:
                    if message.type!=aiohttp.WSMsgType.TEXT: break
                    data=message.json()
                    if data.get('type')!='snapshot':continue
                    d=data['data']
                    assert d['session']['id']==sid
                    assert 'participants' not in d and 'connected_participants' not in d
                    assert not d.get('results') and not d.get('totals')
                    if not first.is_set():
                        assert d['session']['current_activity_id']==aid
                        first.set()
                    seen[i]+=1
            finally:
                assert first.is_set()
        async def attach(i,origin,initial):
            async with semaphore:
                t=time.monotonic()
                if initial:
                    await api(people[i],origin,'POST',join,{'pseudonym':f'QA-{i}'})
                else:
                    assert (await api(people[i],origin,'GET',join+'/participation'))['joined']
                ws=await people[i].ws_connect(ws_url(origin,sid),headers={**HEADERS,'Origin':A},heartbeat=20)
                sockets[i]=ws
                first=asyncio.Event()
                tasks[i]=asyncio.create_task(listen(i,ws,first))
                await asyncio.wait_for(first.wait(),30)
                return ms(t)
        async def vote(i,origin,duplicate):
            async with semaphore:
                t=time.monotonic()
                result=await api(people[i],origin,'POST',join+'/respond',dict(activity_id=aid,option_id='yes' if i%2 else 'no'))
                assert result=={'ok':True,'already_submitted':duplicate}
                return ms(t)
        async def check(origin,count):
            d=await api(admin,origin,'GET',session+'/report.json')
            assert 'participants' not in d and 'pseudonym' not in json.dumps(d)
            row=next(x for x in d['totals'] if x['activity_id']==aid)
            assert row['total']==row['valid']==count,(row['total'],row['valid'])
            return row['valid']
        def live():
            assert len(sockets)==n and all(not ws.closed for ws in sockets.values())
            assert all(not x.done() for x in tasks.values())
        try:
            t0=time.monotonic()
            report['join_and_first_snapshot']=stats(await asyncio.gather(*(attach(i,A if i<250 else B,True) for i in range(n))))
            live()
            report['initial_connections']=len(sockets)
            print('500 connections across A and B')
            report['before_stop_votes']=stats(await asyncio.gather(*(vote(i,A,False) for i in range(250))))
            report['readback_B_before_stop']=await check(B,250)
            live()
            t=time.monotonic()
            primary.kill()
            primary.wait(10)
            await asyncio.wait_for(asyncio.gather(*(tasks[i] for i in range(250))),30)
            report['disconnect_250_ms']=ms(t)
            assert all(not tasks[i].done() for i in range(250,500))
            report['reattach_B']=stats(await asyncio.gather(*(attach(i,B,False) for i in range(250))))
            report['all_reattached_ms_from_stop']=ms(t)
            live()
            print('250 reattached, 250 uninterrupted on B')
            report['retries_on_B']=stats(await asyncio.gather(*(vote(i,B,True) for i in range(250))))
            report['readback_B_after_retries']=await check(B,250)
            report['new_votes_on_B']=stats(await asyncio.gather(*(vote(i,B,False) for i in range(250,500))))
            report['readback_B_before_restart']=await check(B,500)
            live()
            t=time.monotonic()
            restarted=await asyncio.to_thread(launch,stack,env,18081)
            report['restart_ms']=ms(t)
            report['all_retries_on_A']=stats(await asyncio.gather(*(vote(i,A,True) for i in range(500))))
            report['final_readbacks']=[await check(origin,500) for origin in (A,B)]
            live()
            report['final_connections']=len(sockets)
            report['elapsed_ms']=ms(t0)
            report['participant_snapshots_checked']=sum(seen)
            print('500 votes, 750 retries, consistent totals')
        finally:
            await asyncio.gather(*(ws.close() for ws in sockets.values()),return_exceptions=True)
            await asyncio.gather(*tasks.values())
        return report, restarted


def database(stack, tmp):
    # The test creates and owns its cluster. Never reuse DATABASE_URL or a
    # service process from another step, even if a port happens to respond.
    password = secrets.token_hex(32)
    if os.getenv('PG_BIN'):
        pg = Path(os.environ['PG_BIN']).resolve()
        pgenv = dict(PATH=os.environ['PATH'], HOME=tmp, LD_LIBRARY_PATH=str(pg.parent/'lib'))
        data = Path(tmp)/'database'
        pwfile = Path(tmp)/'password'
        pwfile.write_text(password + '\n')
        subprocess.run([pg/'initdb', '-D', data, '-U', 'tester', '-A', 'scram-sha-256',
                        '--pwfile', pwfile, '--no-locale', '-E', 'UTF8'], env=pgenv,
                       stdout=subprocess.DEVNULL, check=True)
        pwfile.unlink()
        log = Path(tmp)/'pg.log'
        db = subprocess.Popen([pg/'postgres', '-D', data, '-h', '127.0.0.1', '-p', '54521', '-k', ''],
                              env=pgenv, stdout=stack.enter_context(log.open('w')), stderr=subprocess.STDOUT)
        stack.callback(db.wait, timeout=20)
        stack.callback(db.terminate)
        def ready():
            return db.poll() is None and 'ready to accept' in log.read_text()
    else:
        name = 'quorivio-qa-' + secrets.token_hex(6)
        db_id = subprocess.check_output([
            'docker','run','--rm','-d','--name',name,'-p','127.0.0.1:54521:5432',
            '-e','POSTGRES_USER=tester','-e','POSTGRES_DB=postgres','-e','POSTGRES_PASSWORD',
            'postgres:18-alpine'], env={**os.environ,'POSTGRES_PASSWORD':password}, text=True).strip()
        stack.callback(subprocess.run, ['docker','rm','-f',db_id], stdout=subprocess.DEVNULL, timeout=30)
        def ready():
            return subprocess.run(['docker','exec',db_id,'pg_isready','-h','127.0.0.1','-U','tester',
                                   '-d','postgres'], stdout=subprocess.DEVNULL, timeout=10).returncode == 0
    for _ in range(120):
        if ready():
            return f'postgres://tester:{password}@127.0.0.1:54521/postgres'
        time.sleep(.25)
    raise RuntimeError('Disposable database failed to start')


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--browser', action='store_true')
    args=parser.parse_args()
    os.chdir(ROOT)
    sha=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    if os.environ.get('GITHUB_SHA',sha)!=sha:
        raise RuntimeError('Checkout mismatch')
    assert (ROOT/'apps/api/dist/server.js').is_file()
    os.environ.update(QUORIVIO_CI_BASE_URL=A, QUORIVIO_CI_REPLICA_URL=B,
        QUORIVIO_CI_ADMIN_EMAIL=email,QUORIVIO_CI_NEW_PASSWORD=new,QUORIVIO_CI_LOAD_TOKEN=token)
    from ci_live_http import client,call
    with tempfile.TemporaryDirectory() as tmp, contextlib.ExitStack() as stack:
        for port in (54521,18080,18081,18082):
            with socket.socket() as sock:
                sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
                sock.bind(('127.0.0.1',port))
        env=dict(PATH=os.environ['PATH'],HOME=tmp,ADMIN_EMAIL=email,ADMIN_PASSWORD=pw,
            AUTH_SECRET=secret,PUBLIC_BASE_URL=A,LOAD_TEST_TOKEN=token,QUORIVIO_ASSET_DIR=tmp+'/assets',
            DATABASE_URL=database(stack,tmp))
        primary=launch(stack,env,18081)
        c=client()
        call(c,'POST','/api/auth/login',dict(email=email,password=pw))
        call(c,'POST','/api/auth/change-password',dict(current_password=pw,new_password=new))
        launch(stack,env,18082)
        result,restarted=asyncio.run(trial(stack,env,primary,sha))
        if args.browser:
            from ci_recovery_browser import recover
            result['browser']=asyncio.run(recover(restarted,FRONT,A,B,HEADERS,email,new))
        result['version'] = json.loads((ROOT / 'package.json').read_text())['version']
        if os.getenv('GITHUB_ACTIONS') == 'true':
            result['workflow_run'] = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
        result['database_mode'] = 'PG_BIN' if os.getenv('PG_BIN') else 'postgres:18-alpine'
        result['node']=subprocess.check_output(['node','--version'],text=True).strip()
        result['aiohttp']=aiohttp.__version__
        if args.output:
            args.output.write_text(json.dumps(result,indent=2)+'\n')
        print('PASS stable recovery',json.dumps(result,sort_keys=True))


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        # Playwright exceptions can include a private join URL. Only log
        # traceback coordinates and the exception class to the Actions console.
        for frame in traceback.extract_tb(exc.__traceback__):
            if Path(frame.filename).parent == ROOT/'tools':
                print(f'{Path(frame.filename).name}:{frame.lineno} {frame.name}', file=sys.stderr)
        sys.exit(f'Recovery lab failed ({type(exc).__name__})')
