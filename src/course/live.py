"""Explicitly opt-in text-only API example. Never imported by the offline CLI.

Only request JSON construction/response parsing is verified offline. There is no
claim that proxy tools, caching, or streaming match Anthropic native semantics.
"""
import argparse
import ipaddress
import json
import multiprocessing
import os
import sys
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler


class LiveError(ValueError):
    pass


def make_request(provider, environ, *, model, prompt, max_tokens=256, timeout=15, retries=0, capability='text'):
    if provider not in ('anthropic', 'openai-compatible', 'vultr-messages'):
        raise LiveError('unknown provider')
    if capability != 'text':
        raise LiveError('This adapter supports text only; tools, streaming, and prompt caching are capability-gated off.')
    if type(max_tokens) is not int or not 1 <= max_tokens <= 4096:
        raise LiveError('max_tokens must be 1–4096')
    if type(timeout) is not int or not 1 <= timeout <= 30:
        raise LiveError('wall timeout must be 1–30 seconds')
    if type(retries) is not int or retries != 0:
        raise LiveError('Retry cap is zero: POST retries may duplicate charges. Retry manually only after checking provider usage.')
    if not isinstance(model, str) or not model.strip() or len(model) > 200:
        raise LiveError('explicit model required (no guessed model IDs)')
    if not isinstance(prompt, str) or not prompt.strip() or len(prompt.encode('utf-8')) > 16000:
        raise LiveError('prompt must contain 1–16000 UTF-8 bytes')
    headers = {'Content-Type': 'application/json'}
    if provider == 'anthropic':
        key = environ.get('ANTHROPIC_API_KEY', '')
        url = 'https://api.anthropic.com/v1/messages'
        headers.update({'x-api-key': key, 'anthropic-version': '2023-06-01'})
    else:
        key = environ.get('COURSE_API_KEY', '')
        base = environ.get('COURSE_API_BASE_URL', '')
        try:
            parsed = urlsplit(base)
            host = parsed.hostname or ''
            try:
                public = ipaddress.ip_address(host).is_global
            except ValueError:
                public = host not in ('localhost',) and not host.endswith(('.localhost', '.local', '.internal'))
            valid = (parsed.scheme == 'https' and host and public and not parsed.username and not parsed.password
                     and not parsed.query and not parsed.fragment and parsed.port in (None, 443)
                     and not any(ch.isspace() for ch in base))
        except ValueError:
            valid = False
        if not valid:
            raise LiveError('COURSE_API_BASE_URL must be public HTTPS, port 443, no credentials/query/fragment')
        if provider == 'vultr-messages':
            url = base.rstrip('/') + '/messages'
            headers.update({'x-api-key': key, 'anthropic-version': '2023-06-01'})
        else:
            url = base.rstrip('/') + '/chat/completions'
            headers['Authorization'] = 'Bearer ' + key
    if not key or '\n' in key or '\r' in key:
        raise LiveError('set the provider API key in your own environment; never commit it')
    return {'provider': provider, 'url': url, 'headers': headers, 'timeout': timeout,
            'payload': {'model': model, 'max_tokens': max_tokens, 'messages': [{'role': 'user', 'content': prompt}]}}


def response_text(provider, response):
    try:
        if provider in ('anthropic', 'vultr-messages'):
            content = response['content']
            if not isinstance(content, list) or not content or any(block.get('type') != 'text' for block in content):
                raise LiveError('non-text content rejected; no tool is executed')
            text = '\n'.join(block['text'] for block in content)
        else:
            message = response['choices'][0]['message']
            if message.get('tool_calls') or message.get('function_call'):
                raise LiveError('tool/function calls rejected; nothing is executed')
            text = message['content']
        if not isinstance(text, str) or not text.strip():
            raise LiveError('provider did not return text')
        return text
    except (KeyError, TypeError, IndexError, AttributeError) as exc:
        raise LiveError('unrecognized provider response; provider compatibility is not guaranteed') from exc


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _worker(config, conn):
    # Runs in a bounded process so a trickling response cannot defeat wall time.
    try:
        req = Request(config['url'], data=json.dumps(config['payload']).encode('utf-8'),
                      headers=config['headers'], method='POST')
        # Never inherit a machine's proxy configuration or follow credential-bearing redirects.
        opener = build_opener(ProxyHandler({}), NoRedirect())
        with opener.open(req, timeout=config['timeout']) as response:
            raw = response.read(1_048_577)
        if len(raw) > 1_048_576:
            raise LiveError('response exceeds 1 MiB cap')
        text = response_text(config['provider'], json.loads(raw))
        conn.send((True, text))
    except Exception:
        # Deliberately omit headers, URLs, raw response bodies, and exception strings.
        conn.send((False, 'API request failed or response unsupported. No automatic retries. Check provider usage before retrying.'))
    finally:
        conn.close()


def send_request(config):
    context = multiprocessing.get_context('spawn')
    parent, child = context.Pipe(duplex=False)
    process = context.Process(target=_worker, args=(config, child))
    process.start()
    child.close()
    try:
        if not parent.poll(config['timeout']):
            raise LiveError('wall-time cap reached; provider may still charge for a submitted request; no retries')
        try:
            ok, value = parent.recv()
        except EOFError as exc:
            raise LiveError('request worker stopped; no retries') from exc
        if not ok:
            raise LiveError(value)
        return value
    finally:
        parent.close()
        if process.is_alive():
            process.terminate()
        process.join(timeout=2)
        if process.is_alive():
            process.kill()
            process.join()


def main(argv=None, environ=None):
    parser = argparse.ArgumentParser(description='Optional paid text-only API example; no request without --live')
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--provider', choices=('anthropic', 'openai-compatible', 'vultr-messages'))
    parser.add_argument('--model')
    parser.add_argument('--prompt', help='non-sensitive prompt; may be visible in shell history; use --prompt-file instead')
    parser.add_argument('--prompt-file', help='UTF-8 file containing non-sensitive prompt (maximum 16000 bytes)')
    parser.add_argument('--max-tokens', type=int, default=256)
    parser.add_argument('--timeout', type=int, default=15, help='total request wall seconds; max 30')
    parser.add_argument('--retries', type=int, default=0, help='only 0 permitted')
    parser.add_argument('--capability', choices=('text', 'tools', 'cache', 'stream'), default='text')
    args = parser.parse_args(argv)
    if not args.live:
        print('OFFLINE: no request made. Use --live with explicit provider/model and your own environment to opt in.\nCapabilities: text only. Tools, cache, and streaming are not supported or treated as interchangeable.')
        return 0
    try:
        prompt = args.prompt
        if args.prompt_file:
            if prompt is not None:
                raise LiveError('choose --prompt or --prompt-file, not both')
            with open(args.prompt_file, 'rb') as stream:
                prompt = stream.read(16001).decode('utf-8')
        config = make_request(args.provider, os.environ if environ is None else environ,
                              model=args.model, prompt=prompt, max_tokens=args.max_tokens,
                              timeout=args.timeout, retries=args.retries, capability=args.capability)
        print(json.dumps({'mode': 'LIVE — may incur charges', 'provider_profile': args.provider,
                          'destination': config['url'], 'requested_model': args.model,
                          'protocol': 'chat-completions' if args.provider == 'openai-compatible' else 'messages',
                          'max_output_tokens': args.max_tokens, 'wall_seconds': args.timeout, 'retries': 0,
                          'warning': 'Vultr open models are NOT Claude; compatible format does not establish native feature parity.' if args.provider == 'vultr-messages' else 'Model identity and native feature parity must be verified independently.'}, ensure_ascii=True), file=sys.stderr)
        result = send_request(config)
        # Render model text as JSON, escaping terminal control sequences. Never execute it.
        print(json.dumps({'provider': args.provider, 'requested_model': args.model,
                          'actual_model_identity': 'unverified by this text-only adapter',
                          'untrusted_model_text': result}, ensure_ascii=True))
        return 0
    except (LiveError, OSError, UnicodeError) as exc:
        # Configuration errors contain no API keys. Transport errors are redacted in _worker.
        print(f'Error: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
