"""Exercise the real HTTP worker only against an owned synthetic loopback fixture.

This calls the internal transport with hand-built test config, not the public
HTTPS configuration builder. It proves no paid/provider inference semantics.
"""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import secrets
import threading
import time
import unittest

from course.live import LiveError, send_request


@contextmanager
def fixture(mode):
    key = secrets.token_urlsafe(24)
    seen = []
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

        def do_POST(self):
            if self.headers.get('x-api-key') != key:
                self.send_error(401)
                return
            body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            seen.append(body)
            if mode == 'redirect':
                self.send_response(307)
                self.send_header('Location', '/must-not-follow')
                self.end_headers()
                return
            if mode == 'timeout':
                time.sleep(2)
            if mode == 'large':
                response = b'x' * 1_048_577
            else:
                response = json.dumps({'content': [{'type': 'text', 'text': 'SYNTHETIC TRANSPORT TEST; not a model response'}]}).encode()
            try:
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(response)))
                self.end_headers()
                self.wfile.write(response)
            except (BrokenPipeError, ConnectionResetError):
                pass
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        config = dict(provider='anthropic', url=f'http://127.0.0.1:{server.server_address[1]}/fixture',
                      headers={'Content-Type': 'application/json', 'x-api-key': key}, timeout=1,
                      payload={'model': 'synthetic-test', 'max_tokens': 16, 'messages': [{'role': 'user', 'content': 'test'}]})
        yield config, seen
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)


class TransportTests(unittest.TestCase):
    def test_real_worker_roundtrip_no_provider_request(self):
        with fixture('text') as (config, seen):
            self.assertIn('SYNTHETIC TRANSPORT TEST', send_request(config))
            self.assertEqual(len(seen), 1)
            self.assertEqual(seen[0]['max_tokens'], 16)

    def test_redirect_is_not_followed_or_retried(self):
        with fixture('redirect') as (config, seen):
            with self.assertRaises(LiveError):
                send_request(config)
            self.assertEqual(len(seen), 1)

    def test_wall_timeout_is_bounded_and_no_retry(self):
        with fixture('timeout') as (config, seen):
            start = time.monotonic()
            with self.assertRaises(LiveError):
                send_request(config)
            self.assertLess(time.monotonic() - start, 2.5)
            self.assertEqual(len(seen), 1)

    def test_response_size_cap_rejects_large_fixture(self):
        with fixture('large') as (config, seen):
            with self.assertRaises(LiveError):
                send_request(config)
            self.assertEqual(len(seen), 1)
