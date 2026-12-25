"""Browser-launch home isolation: writable tmpfs paths and no worker credentials."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from visual_export import _browser_environment, _serve_internal, CAPTURE_ORIGIN

class IsolatedBrowserEnvironment(unittest.TestCase):
    def test_browser_can_write_private_home_without_inheriting_token(self):
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, {
            'QUORIVIO_WORKER_TOKEN': 'SENSITIVE_EPHEMERAL_WORKER_TOKEN',
            'QUORIVIO_CAPTURE_BASE_URL': 'http://example.invalid:8099',
            'DATABASE_URL': 'DO_NOT_INHERIT',
        }):
            result = _browser_environment(Path(root))
            self.assertEqual(set(result), {
                'HOME', 'XDG_CONFIG_HOME', 'XDG_CACHE_HOME',
                'XDG_RUNTIME_DIR', 'PATH', 'LANG',
            })
            for key in ('HOME', 'XDG_CONFIG_HOME', 'XDG_CACHE_HOME', 'XDG_RUNTIME_DIR'):
                folder = Path(result[key])
                self.assertTrue(folder.is_dir())
                self.assertTrue(os.access(folder, os.W_OK))
                self.assertEqual(folder.stat().st_mode & 0o777, 0o700)
            self.assertNotIn('SENSITIVE_EPHEMERAL_WORKER_TOKEN', str(result))
            self.assertNotIn('DATABASE_URL', result)

    def test_internal_transport_refuses_redirects_and_unrelated_requests(self):
        client, route = Mock(), Mock()
        origin = 'http://quorivio-api:8080'
        route.request.method = 'GET'
        route.request.url = CAPTURE_ORIGIN + '/assets/main.js'
        client.get.return_value.status = 302
        _serve_internal(route, client, origin)
        client.get.assert_called_once_with(origin + '/assets/main.js', headers={},
                                           max_redirects=0, timeout=30000)
        route.abort.assert_called_once()
        route.fulfill.assert_not_called()
        client.get.return_value.dispose.assert_called_once()
        for method, url in [('GET', 'https://other.invalid/main.js'),
                            ('GET', CAPTURE_ORIGIN + '//other.invalid'),
                            ('POST', CAPTURE_ORIGIN + '/assets/main.js')]:
            route.request.method, route.request.url = method, url
            _serve_internal(route, client, origin)
        self.assertEqual(route.abort.call_count, 4)
        self.assertEqual(client.get.call_count, 1)


if __name__ == '__main__':
    unittest.main()
