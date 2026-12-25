"""Use only with a fresh disposable Quorivio database and bootstrap admin."""
from io import BytesIO
import subprocess
import json
from PIL import Image
from pptx import Presentation
import os
import secrets
import time
from urllib.error import URLError

import ci_visual_export_smoke as smoke


def check_document(view, fmt, payload):
    """The first page differs by role. Both must end on the same second slide."""
    if fmt == 'pdf':
        info = subprocess.run(['pdfinfo', '-'], input=payload, capture_output=True,
                              check=True, timeout=15, env={'PATH': os.environ['PATH'], 'LC_ALL': 'C'})
        if not any(row.split() == [b'Pages:', b'2'] for row in info.stdout.splitlines()):
            raise smoke.SmokeFailure('Expected a two-page PDF')
        def page(index):
            number = str(index + 1)
            return subprocess.run(['pdftoppm', '-f', number, '-l', number, '-singlefile',
                                   '-scale-to', '320', '-png', '-'], input=payload,
                                  capture_output=True, check=True, timeout=15).stdout
    else:
        slides = Presentation(BytesIO(payload)).slides
        if len(slides) != 2:
            raise smoke.SmokeFailure('Expected two PPTX slides')
        def page(index):
            return slides[index].shapes[0].image.blob
    first = (255, 170, 187) if view == 'presenter' else (187, 255, 170)
    for index, expected in enumerate((first, (170, 187, 255))):
        with Image.open(BytesIO(page(index))) as image:
            pixel = image.convert('RGB').getpixel((image.width // 2, image.height // 2))
            if max(abs(x - y) for x, y in zip(expected, pixel)) > 12:
                raise smoke.SmokeFailure(f'Unexpected {view} {fmt} page {index+1} background: {pixel}')


def run():
    base = smoke.validated_base(os.environ['QUORIVIO_EXPORT_SMOKE_URL'])
    if not base.startswith('http://127.0.0.1:'):
        raise smoke.SmokeFailure('Disposable loopback instance required')
    client = smoke.make_opener()
    for _ in range(90):
        try:
            if smoke.http_request(client, base, '/api/health/ready', timeout=2)[0] == 200:
                break
        except (URLError, TimeoutError):
            pass
        time.sleep(0.5)
    else:
        raise smoke.SmokeFailure('API did not start')

    def request(method, route, data, expected=200):
        status, _, body = smoke.http_request(client, base, '/api/' + route,
                                            data=json.dumps(data).encode(), method=method)
        if status != expected:
            raise smoke.SmokeFailure(f'{method} {route.split("/")[0]} failed (HTTP {status})')
        return json.loads(body)

    email = os.environ['ADMIN_EMAIL']
    initial = os.environ['ADMIN_PASSWORD']
    password = secrets.token_hex(24)
    if not request('POST', 'auth/login', dict(email=email, password=initial)).get('must_change_password'):
        raise smoke.SmokeFailure('Expected a new disposable bootstrap account')
    request('POST', 'auth/change-password', dict(current_password=initial, new_password=password))
    request('POST', 'auth/login', dict(email=email, password=password))
    sid = request('POST', 'sessions', dict(title='Visual export – prova'), 201)['id']
    path = f'sessions/{sid}/activities'
    pages = [request('POST', path, dict(title=title, type='poll',
             options=[dict(id='yes', label='Yes'), dict(id='no', label='No')]), 201)['id']
             for title in ('Presenter', 'Audience', 'Shared')]
    for index, page in enumerate(pages):
        design = dict(backgroundColor=('#FFAABB', '#BBFFAA', '#AABBFF')[index], widgets=[{
            'id': 'ci-text', 'kind': 'text', 'label': ('Presenter', 'Audience', 'Shared')[index],
            'position': dict(x=10, y=12, width=70, height=20)}])
        if index == 0:
            design['audiencePageId'] = pages[1]
        if index == 1:
            design['presenterHidden'] = True
        request('PATCH', f'{path}/{page}/design', dict(page_design=design, result_design=dict(widgets=[])))

    os.environ.update(QUORIVIO_EXPORT_SMOKE_SESSION_ID=sid, QUORIVIO_EXPORT_SMOKE_EMAIL=email,
                      QUORIVIO_EXPORT_SMOKE_PASSWORD=password)
    smoke.run(check_document=check_document)


if __name__ == '__main__':
    run()
