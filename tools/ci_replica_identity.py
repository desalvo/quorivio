"""Loopback CI only. Recover and authenticate across two real API processes."""
import os
import secrets
from pathlib import Path

import aiohttp


async def run(a, b, headers, admin, capture):
    if (not __debug__ or (a, b) != ('http://127.0.0.1:8080', 'http://127.0.0.1:8081')
            or not os.getenv('GITHUB_RUN_ID', '').isdigit()
            or len(headers.get('X-Quorivio-Load-Token', '')) < 32):
        raise RuntimeError('disposable two-replica CI required')
    path = Path(capture)
    if path.is_symlink() or not path.is_file() or path.stat().st_mode & 0o077:
        raise RuntimeError('private loopback SMTP capture required')
    import ci_password_recovery_postgres as reset
    import ci_email_mfa_postgres as mfa
    if reset.CAPTURE != path or mfa.CAPTURE != path:
        raise RuntimeError('inconsistent TLS sink')

    async def call(client, host, route, data=None, expected=200):
        async with client.request('GET' if data is None else 'POST', host + '/api/' + route,
                                  headers=headers, json=data, allow_redirects=False) as response:
            if response.status != expected:
                raise AssertionError(f'{route}: expected {expected}, got {response.status}')
            return await response.json()

    def session():
        return aiohttp.ClientSession(cookie_jar=aiohttp.CookieJar(unsafe=True),
                                     timeout=aiohttp.ClientTimeout(total=15))

    email = f'ci-email-mfa-{secrets.token_hex(10)}@example.invalid'
    initial, current, replacement = [secrets.token_hex(24) for _ in range(3)]
    await call(admin, a, 'admin/users', dict(email=email, temporary_password=initial, role='user'), 201)
    async with session() as old, session() as account, session() as fresh:
        for provider in ('google', 'github', 'facebook'):
            unavailable = await call(fresh, b, f'auth/social/{provider}/start', expected=404)
            assert unavailable['error'] == 'provider_unavailable'
        await call(fresh, a, 'auth/me', expected=401)
        await call(old, a, 'auth/login', dict(email=email, password=initial))
        await call(old, a, 'auth/change-password', dict(current_password=initial, new_password=current))
        await call(old, b, 'auth/login', dict(email=email, password=current))
        assert (await call(old, a, 'auth/me'))['email'] == email
        offset = reset.mail_count()
        await call(account, a, 'auth/password-reset/request', dict(email=email), 202)
        payload = dict(token=reset.receive_link(offset, email), new_password=replacement)
        await call(account, b, 'auth/password-reset/confirm', payload)
        await call(fresh, a, 'auth/password-reset/confirm', payload, 400)
        for host in (a, b):
            await call(old, host, 'auth/me', expected=401)
        await call(account, a, 'auth/login', dict(email=email, password=replacement))
        offset = reset.mail_count()
        pending = await call(account, a, 'auth/email-mfa/settings', dict(enabled=True, password=replacement))
        await call(account, b, 'auth/email-mfa/enrollment/confirm',
                   dict(challenge_id=pending['challenge_id'], code=mfa.receive_code(offset, 10)))
        login = await call(fresh, b, 'auth/login', dict(email=email, password=replacement))
        assert login['mfa_required'] and login['methods'] == ['email']
        challenge = dict(challenge_id=login['challenge_id'])
        offset = reset.mail_count()
        # B deliberately lacks SMTP. It must roll back without consuming the challenge.
        failure = await call(fresh, b, 'auth/mfa/challenge/email', challenge, 503)
        assert failure['error'] == 'email_mfa_smtp_unavailable' and reset.mail_count() == offset
        await call(fresh, a, 'auth/me', expected=401)
        await call(fresh, a, 'auth/mfa/challenge/email', challenge)
        otp = dict(**challenge, code=mfa.receive_code(offset, 5))
        assert email in mfa.messages()[-1]['recipient']
        assert (await call(fresh, b, 'auth/email-mfa/verify', otp))['email'] == email
        await call(old, a, 'auth/email-mfa/verify', otp, 401)
        assert (await call(fresh, a, 'auth/me'))['email'] == email
    print('PASS RC345 C1-C3: cross-replica reset, revocation, SMTP fallback, MFA replay and disabled SSO')
