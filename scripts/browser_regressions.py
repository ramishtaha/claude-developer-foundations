#!/usr/bin/env python3
"""Two-lesson audit regressions with disposable synthetic data and browser state."""
from functools import partial
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'tests'), str(ROOT / 'scripts')]
from course.reader import build_reader
from test_content import sample
from browser_smoke import QuietHandler


def main():
    from playwright.sync_api import sync_playwright, expect
    reports = []
    key = 'claude-foundations-progress-v1'
    with tempfile.TemporaryDirectory(prefix='course-audit-regressions-') as tmp:
        root = Path(tmp)
        first, second = sample(), sample()
        second.update(id='second', title='Second synthetic lesson')
        build_reader([first, second], root, ROOT / 'web')
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(root)))
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                for width in (1280, 390):
                    context = browser.new_context(viewport={'width': width, 'height': 900}, accept_downloads=True)
                    page = context.new_page(); errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    base = f'http://127.0.0.1:{server.server_address[1]}/'
                    page.goto(base + '#second')
                    expect(page.get_by_role('heading', name='Second synthetic lesson', exact=True)).to_be_visible()
                    page.get_by_role('link', name='Skip to lesson').focus(); page.keyboard.press('Enter')
                    expect(page.get_by_role('heading', name='Second synthetic lesson', exact=True)).to_be_visible()
                    expect(page.locator('#lesson')).to_be_focused()
                    assert page.url.endswith('#second')
                    for fragment in ['%', 'does-not-exist']:
                        page.evaluate('(fragment) => { location.hash = fragment; }', fragment)
                        expect(page.get_by_role('heading', name='Schema test', exact=True)).to_be_visible()
                    assert not errors, errors
                    for index, raw in enumerate(['{malformed JSON', '{"version":2,"lessons":{}}', '{"version":1,"lessons":[]}', '{"version":1,"lessons":{"test":[]}}']):
                        page.evaluate('([key, raw]) => localStorage.setItem(key, raw)', [key, raw]); page.reload()
                        expect(page.locator('#recovery-warning')).to_contain_text('saving is blocked')
                        with page.expect_download() as info:
                            page.get_by_role('button', name='Download original stored progress backup').click()
                        backup = root / f'raw-{width}-{index}.json'; info.value.save_as(backup)
                        assert backup.read_text() == raw
                        page.get_by_label('B', exact=True).check(); page.get_by_role('button', name='Submit answer').click()
                        assert page.evaluate('(key) => localStorage.getItem(key)', key) == raw
                        expect(page.locator('#recovery-warning')).to_be_visible()
                        page.once('dialog', lambda dialog: dialog.dismiss()); page.get_by_role('button', name='Reset browser progress', exact=True).click()
                        assert page.evaluate('(key) => localStorage.getItem(key)', key) == raw
                        page.once('dialog', lambda dialog: dialog.accept()); page.get_by_role('button', name='Reset browser progress', exact=True).click()
                        expect(page.locator('#recovery')).not_to_be_visible()
                        assert json.loads(page.evaluate('(key) => localStorage.getItem(key)', key)) == {'version': 1, 'lessons': {}}
                    page.get_by_label('B', exact=True).check(); page.get_by_role('button', name='Submit answer').click()
                    expect(page.locator('#overview')).to_contain_text('1/2 quiz questions attempted')
                    page.reload(); expect(page.locator('#overview')).to_contain_text('1/2 quiz questions attempted')
                    expect(page.get_by_text('Correct answer:', exact=False)).to_have_count(0)
                    page.once('dialog', lambda dialog: dialog.accept()); page.get_by_role('button', name='Reset this lesson progress').click()
                    expect(page.locator('#overview')).to_contain_text('0/2 quiz questions attempted')
                    assert not errors, errors
                    reports.append({'width': width, 'F1_raw_preserved_and_explicit_recovery': 'passed', 'F3_skip_current_lesson': 'passed', 'F5_malformed_and_unknown_fragment': 'passed', 'saved_question_counters_and_lesson_reset': 'passed', 'page_errors': errors})
                    context.close()
                context = browser.new_context()
                context.add_init_script("Object.defineProperty(window, 'localStorage', {get() { throw new Error('storage disabled for test'); }});")
                page = context.new_page(); page.goto(base)
                expect(page.locator('#recovery-warning')).to_contain_text('unavailable')
                page.get_by_label('B', exact=True).check(); page.get_by_role('button', name='Submit answer').click()
                expect(page.locator('#status')).to_contain_text('memory only')
                page.once('dialog', lambda dialog: dialog.accept()); page.get_by_role('button', name='Reset browser progress', exact=True).click()
                expect(page.locator('#status')).to_contain_text('Reset failed')
                context.close(); browser.close()
        finally:
            server.shutdown(); server.server_close(); thread.join(timeout=3)
    print(json.dumps({'synthetic_only': True, 'audit_regressions': reports, 'disabled_storage': 'passed'}, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
