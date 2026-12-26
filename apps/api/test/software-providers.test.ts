import { test } from 'node:test';
import { strict as assert } from 'node:assert';
import { authorizationUrl, fetchOidcJson, nonce, pkceChallenge, validateDiscovery } from '../src/oidc.ts';
import { exchangeSocialCode, socialAuthorizationUrl, socialSubject } from '../src/social-oauth.ts';

test('Google discovery, authorization and unavailable service with simulated transport', async t => {
  const issuer = 'https://accounts.google.com';
  const p = {id: 'google', issuer, clientId: nonce(), clientSecret: nonce(),
    redirectUri: 'https://app.example.org/api/auth/oidc/google/callback'};
  const doc = {issuer, authorization_endpoint: issuer+'/o/oauth2/v2/auth',
    token_endpoint: 'https://oauth2.googleapis.com/token', jwks_uri: 'https://www.googleapis.com/oauth2/v3/certs'};
  const discovery = issuer + '/.well-known/openid-configuration';
  let offline = false;
  t.mock.method(globalThis, 'fetch', async (url: string, init: RequestInit) => {
    assert.equal(url, discovery);
    assert.equal(init.redirect, 'error');
    return offline ? new Response(null, {status: 503}) : Response.json(doc);
  });
  const d = validateDiscovery(p, await fetchOidcJson(discovery));
  const state = nonce(), challenge = pkceChallenge(nonce()), requestNonce = nonce();
  const url = new URL(authorizationUrl(p, d, state, challenge, requestNonce));
  assert.equal(url.origin + url.pathname, doc.authorization_endpoint);
  for (const [key, value] of Object.entries({state, nonce: requestNonce, code_challenge: challenge,
    code_challenge_method: 'S256', redirect_uri: p.redirectUri, client_id: p.clientId})) {
    assert.equal(url.searchParams.get(key), value);
  }
  offline = true;
  await assert.rejects(fetchOidcJson(discovery), /oidc_provider_unavailable/);
});

for (const id of ['github', 'facebook'] as const) {
  test(id + ' simulated authorization, exchange, profile and outage', async t => {
    const p = {id, clientId: nonce(), clientSecret: nonce(),
      redirectUri: 'https://app.example.org/api/auth/social/'+id+'/callback'};
    const state = nonce(), code = nonce(), token = nonce();
    const auth = new URL(socialAuthorizationUrl(p, state));
    assert.equal(auth.hostname, id === 'github' ? 'github.com' : 'www.facebook.com');
    assert.equal(auth.searchParams.get('state'), state);
    assert.equal(auth.searchParams.get('redirect_uri'), p.redirectUri);
    let offline = false;
    t.mock.method(globalThis, 'fetch', async (url: string, init: RequestInit) => {
      const endpoint = new URL(url);
      const exchange = init.method === 'POST';
      assert.equal(endpoint.hostname, id === 'facebook' ? 'graph.facebook.com' :
        (exchange ? 'github.com' : 'api.github.com'));
      assert.equal(init.redirect, 'error');
      if (offline) return new Response(null, {status: 503});
      if (exchange) {
        const body = init.body as URLSearchParams;
        assert.equal(body.get('code'), code);
        assert.equal(body.get('redirect_uri'), p.redirectUri);
        return Response.json({access_token: token});
      }
      assert.equal(new Headers(init.headers).get('authorization'), 'Bearer '+token);
      return Response.json({id: '12345'});
    });
    assert.equal(await socialSubject(p, await exchangeSocialCode(p, code)), '12345');
    offline = true;
    await assert.rejects(exchangeSocialCode(p, nonce()), /social_exchange_failed/);
    await assert.rejects(socialSubject(p, token));
  });
}
