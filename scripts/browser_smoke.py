#!/usr/bin/env python3
"""Optional real-browser smoke test using a synthetic test-only lesson."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'tests')]
from course.reader import build_reader
from test_content import sample


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def main():
    try:
        from playwright.sync_api import sync_playwright, expect
    except ImportError:
        print('Install development-only playwright and Chromium separately; no runtime dependency is required.', file=sys.stderr)
        return 2
    result = []
    with tempfile.TemporaryDirectory(prefix='course-browser-test-') as temp:
        root = Path(temp)
        lesson = sample()
        lesson['theory_markdown'] = ('## Mechanism\n\nA real paragraph with `inline_code` and [source](https://example.org/docs).\n\n'
                                     '```python\nprint("<tag>")\n```\n\n- First item\n- Second item\n\n'
                                     '## Choices\n\nFind the searchneedle in this explanation.\n\n'
                                     '| Route | Identity |\n| --- | --- |\n| Messages | Not necessarily Claude |\n\n'
                                     '[Reference source][docs]\n\n'
                                     '## Counterexample\n\n<script>window.__course_xss=true</script>\n\n'
                                     '[unsafe](javascript:alert) <img src=x onerror=alert(1)>')
        lesson['objectives'] = ['Classify invalid/auth/permission/rate/overload/timeout/failure/boundary/identity cases.']
        lesson['lab']['steps'] = ['From repository root: `PYTHONPATH=src python -m workbench lab 01 --variant baseline`',
                                  'Repeat with `--variant perturbed`; inspect the changed result.']
        lesson['lab']['expected_observation'] = 'Main lab expected observation is visible without a reveal.'
        build_reader([lesson], root, ROOT / 'web')
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(root)))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(headless=True)
                for width in (1280, 390):
                    context = browser.new_context(viewport={'width': width, 'height': 900}, accept_downloads=True)
                    page = context.new_page()
                    errors, external = [], []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    port = server.server_address[1]
                    page.on('request', lambda request: external.append(request.url) if not request.url.startswith(f'http://127.0.0.1:{port}/') else None)
                    page.goto(f'http://127.0.0.1:{port}/')
                    expect(page.get_by_role('heading', name='Schema test', exact=True)).to_be_visible()
                    assert page.evaluate('window.__course_xss') is None
                    page.keyboard.press('Tab')
                    expect(page.get_by_role('link', name='Skip to lesson')).to_be_focused()
                    expect(page.locator('.theory-chunk')).to_have_count(3)
                    expect(page.get_by_text('Main lab expected observation is visible without a reveal.', exact=True)).to_be_visible()
                    expect(page.get_by_role('heading', name='Main lab — specialized workbench')).to_be_visible()
                    expect(page.get_by_role('heading', name='Supplemental concept check — not the main lab')).to_be_visible()
                    page.get_by_role('button', name='Expand all theory').click()
                    expect(page.locator('.theory-chunk[open]')).to_have_count(3)
                    expect(page.locator('code').filter(has_text='inline_code')).to_be_visible()
                    expect(page.locator('pre code')).to_contain_text('print("<tag>")')
                    expect(page.get_by_role('link', name='source', exact=True)).to_have_attribute('href', 'https://example.org/docs')
                    expect(page.locator('a[href^="javascript:"]')).to_have_count(0)
                    expect(page.locator('img')).to_have_count(0)
                    expect(page.get_by_text('First item', exact=True)).to_be_visible()
                    expect(page.get_by_role('columnheader', name='Route')).to_be_visible()
                    expect(page.get_by_role('link', name='Reference source', exact=True)).to_have_attribute('href', 'https://example.org/docs')
                    page.get_by_role('button', name='Collapse all theory').click()
                    expect(page.locator('.theory-chunk[open]')).to_have_count(0)
                    page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
                    expect(page.locator('.theory-chunk[open]')).to_have_count(3)
                    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
                    expect(page.locator('.theory-chunk[open]')).to_have_count(0)
                    page.get_by_label('Search course').fill('searchneedle')
                    expect(page.get_by_role('link', name='Schema test', exact=True)).to_be_visible()
                    expect(page.locator('#search-results')).to_contain_text('1 matching lesson')
                    page.get_by_label('Search course').fill('')
                    expect(page.locator('#overview')).to_contain_text('0/1 lessons self-reported complete')
                    hint = page.get_by_text('Hint 1', exact=True)
                    hint.focus()
                    hint.press('Space')
                    expect(hint.locator('..')).to_have_attribute('open', '')
                    reveal = page.get_by_text('Reveal prediction answer', exact=True)
                    reveal.focus()
                    reveal.press('Enter')
                    expect(reveal.locator('..')).to_have_attribute('open', '')
                    expect(page.get_by_text('Correct answer:', exact=False)).to_have_count(0)
                    page.get_by_label('A', exact=True).check()
                    page.get_by_role('button', name='Submit answer').focus()
                    page.keyboard.press('Enter')
                    expect(page.get_by_text('Not yet.', exact=False)).to_be_visible()
                    page.get_by_label('A', exact=True).uncheck()
                    page.get_by_label('B', exact=True).check()
                    page.get_by_role('button', name='Submit answer').click()
                    expect(page.get_by_text('Correct.', exact=True)).to_be_visible()
                    page.get_by_role('button', name='Run supplemental concept check').click()
                    expect(page.locator('.fixture-transcript')).to_contain_text('WITHIN CAP')
                    page.get_by_label('Fixture input:').select_option('perturbed')
                    page.get_by_role('button', name='Run supplemental concept check').click()
                    expect(page.locator('.fixture-transcript')).to_contain_text('REJECT')
                    page.get_by_label('Check', exact=True).check()
                    page.get_by_role('button', name='Save self-reported completion').click()
                    page.reload()
                    expect(page.get_by_label('Check', exact=True)).to_be_checked()
                    with page.expect_download() as download:
                        page.get_by_role('button', name='Export browser progress').click()
                    export = root / f'export-{width}.json'
                    download.value.save_as(export)
                    assert json.loads(export.read_text())['lessons']['test']['complete'] is True
                    page.once('dialog', lambda dialog: dialog.accept())
                    page.get_by_role('button', name='Reset browser progress').click()
                    expect(page.get_by_label('Check', exact=True)).not_to_be_checked()
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    assert not errors, errors
                    assert not external, external
                    result.append({'width': width, 'safe_semantic_markdown_and_tables': 'passed', 'theory_chunks_search_print': 'passed', 'main_vs_supplemental_lab': 'passed', 'quiz_retry': 'passed', 'keyboard_reveal': 'passed',
                                   'lab_perturbation': 'passed', 'progress_export_reset': 'passed',
                                   'horizontal_overflow': False, 'external_requests': len(external), 'page_errors': errors})
                    context.close()
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)
    print(json.dumps({'synthetic_test_only': True, 'browser_smoke': result}, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
