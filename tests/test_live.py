import importlib.util
import io
from contextlib import redirect_stderr, redirect_stdout
import unittest


class LiveTests(unittest.TestCase):
    def test_provider_payloads_and_capability_gates(self):
        self.assertIsNotNone(importlib.util.find_spec('course.live'), 'opt-in API adapter missing')
        from course.live import make_request, LiveError
        common = dict(model='user-selected-model', prompt='Test-only prompt', max_tokens=128, timeout=5, retries=0)
        native = make_request('anthropic', {'ANTHROPIC_API_KEY': 'unit-test-not-a-credential'}, **common)
        self.assertEqual(native['url'], 'https://api.anthropic.com/v1/messages')
        self.assertEqual(native['payload']['max_tokens'], 128)
        self.assertNotIn('stream', native['payload'])
        proxy = make_request('openai-compatible', {'COURSE_API_KEY': 'unit-test-not-a-credential', 'COURSE_API_BASE_URL': 'https://example.org/v1'}, **common)
        self.assertEqual(proxy['url'], 'https://example.org/v1/chat/completions')
        self.assertIn('Authorization', proxy['headers'])
        for overrides in [dict(max_tokens=4097), dict(timeout=31), dict(retries=1), dict(capability='tools'), dict(capability='stream'), dict(capability='cache')]:
            kwargs = {**common, **overrides}
            with self.subTest(overrides=overrides), self.assertRaises(LiveError):
                make_request('openai-compatible', {'COURSE_API_KEY': 'x', 'COURSE_API_BASE_URL': 'https://example.org/v1'}, **kwargs)
        for url in ['http://example.org/v1', 'https://user:pass@example.org/v1', 'https://example.org/v1?key=x', 'https://127.0.0.1/v1', 'https://localhost/v1']:
            with self.subTest(url=url), self.assertRaises(LiveError):
                make_request('openai-compatible', {'COURSE_API_KEY': 'x', 'COURSE_API_BASE_URL': url}, **common)

    def test_vultr_messages_uses_distinct_identity_and_messages_shape(self):
        from course.live import make_request, response_text, LiveError
        config = make_request('vultr-messages', {'COURSE_API_KEY': 'synthetic-not-a-key', 'COURSE_API_BASE_URL': 'https://example.org/v1'}, model='actual-open-model-id', prompt='test', max_tokens=64, timeout=2, retries=0)
        self.assertEqual(config['url'], 'https://example.org/v1/messages')
        self.assertEqual(config['headers']['x-api-key'], 'synthetic-not-a-key')
        self.assertEqual(config['headers']['anthropic-version'], '2023-06-01')
        self.assertNotIn('Authorization', config['headers'])
        self.assertEqual(response_text('vultr-messages', {'content': [{'type': 'text', 'text': 'synthetic open-model wire fixture'}]}), 'synthetic open-model wire fixture')
        with self.assertRaises(LiveError):
            make_request('vultr-messages', {'COURSE_API_KEY': 'synthetic-not-a-key', 'COURSE_API_BASE_URL': 'https://example.org/v1'}, model='actual-open-model-id', prompt='test', capability='cache')

    def test_live_is_explicit_and_no_network_by_default(self):
        from course.live import main
        with redirect_stdout(io.StringIO()) as output, redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(main([]), 0)
            self.assertNotEqual(main(['--live', '--provider', 'anthropic', '--model', 'x', '--prompt', 'test'], environ={}), 0)
        self.assertIn('OFFLINE', output.getvalue())
        self.assertIn('set the provider API key', errors.getvalue())

    def test_response_is_only_text_not_tool_execution(self):
        from course.live import response_text, LiveError
        self.assertEqual(response_text('anthropic', {'content': [{'type': 'text', 'text': 'safe'}]}), 'safe')
        self.assertEqual(response_text('openai-compatible', {'choices': [{'message': {'content': 'safe'}}]}), 'safe')
        for provider, response in [('anthropic', {'content': [{'type': 'tool_use', 'name': 'shell'}]}),
                                   ('openai-compatible', {'choices': [{'message': {'tool_calls': [{'name': 'shell'}]}}]})]:
            with self.assertRaises(LiveError):
                response_text(provider, response)
