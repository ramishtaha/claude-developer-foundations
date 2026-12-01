#!/usr/bin/env python3
"""Real authored-course browser integration; no fabricated course data or inference.

Uses temporary generated assets and an isolated browser context. Checklist clicks
exercise UI state, not claims that a learner completed terminal labs. Editorial
coverage and live-provider semantics need separate review.
"""
from functools import partial
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'scripts')]
from course.content import load_lessons
from course.reader import build_reader
from browser_smoke import QuietHandler


def main():
    from playwright.sync_api import sync_playwright, expect
    lessons = load_lessons(ROOT)
    if len(lessons) != 27:
        raise ValueError(f'Expected 27 authored lessons for this acceptance pass, found {len(lessons)}; do not certify partial arrivals')
    missing_main_links = [lesson['id'] for lesson in lessons if not all(f'python -m workbench lab {lesson["id"]} --variant {variant}' in '\n'.join(lesson['lab']['steps']) for variant in ('baseline', 'perturbed'))]
    reports = []
    with tempfile.TemporaryDirectory(prefix='course-real-integration-') as temp:
        root = Path(temp); build_reader(lessons, root, ROOT / 'web')
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(root)))
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                for width in (1280, 390):
                    context = browser.new_context(viewport={'width': width, 'height': 950}, accept_downloads=True)
                    page = context.new_page(); errors, external = [], []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    base = f'http://127.0.0.1:{server.server_address[1]}/'
                    page.on('request', lambda request: external.append(request.url) if not request.url.startswith(base) else None)
                    page.goto(base)
                    question_total = sum(len(lesson['quiz']) for lesson in lessons)
                    expect(page.locator('#overview')).to_contain_text(f'0/{question_total} quiz questions attempted')
                    for lesson_index, lesson in enumerate(lessons):
                        page.goto(base + '#' + lesson['id'])
                        expect(page.locator('#lesson').get_by_role('heading', name=lesson['title'], exact=True)).to_be_visible()
                        expect(page.locator('.theory-chunk')).to_have_count(3)
                        page.get_by_role('link', name='Skip to lesson').focus(); page.keyboard.press('Enter')
                        expect(page.locator('#lesson')).to_be_focused()
                        assert page.url.endswith('#' + lesson['id'])
                        page.get_by_role('button', name='Expand all theory').click()
                        expect(page.locator('.theory-chunk[open]')).to_have_count(3)
                        # All source theory blocks must remain rendered (not excerpts).
                        assert len(page.locator('#theory .prose').all_text_contents()) == 3
                        main_steps = page.locator('.main-lab > ol > li')
                        expect(main_steps).to_have_count(len(lesson['lab']['steps']))
                        assert all(main_steps.nth(i).inner_text().strip() for i in range(len(lesson['lab']['steps'])))
                        expected = page.locator('.main-lab h3').filter(has_text='Expected observations and checkpoints').locator('xpath=following-sibling::*[1]')
                        expect(expected).to_be_visible()
                        assert expected.inner_text().strip()
                        expect(page.get_by_role('heading', name='Supplemental concept check — not the main lab')).to_be_visible()
                        if lesson['id'] in missing_main_links:
                            expect(page.locator('.integration-warning')).to_be_visible()
                        hint = page.get_by_text('Hint 1', exact=True).first; hint.focus(); hint.press('Enter')
                        expect(hint.locator('..')).to_have_attribute('open', '')
                        prediction = page.get_by_text('Reveal prediction answer', exact=True); prediction.focus(); prediction.press('Space')
                        expect(prediction.locator('..')).to_have_attribute('open', '')
                        first = lesson['quiz'][0]
                        form = page.locator('#lesson form').first
                        checks = form.locator('input[type=checkbox]')
                        wrong_index = next((i for i in range(len(first['options'])) if i not in first['correct']), None)
                        if wrong_index is not None:
                            checks.nth(wrong_index).check()
                        else:
                            checks.nth(first['correct'][0]).check()
                        form.get_by_role('button', name='Submit answer').click()
                        expect(form.get_by_text('Not yet.', exact=False)).to_be_visible()
                        for i in range(len(first['options'])):
                            checks.nth(i).set_checked(i in first['correct'])
                        form.get_by_role('button', name='Submit answer').click()
                        expect(form.get_by_text('Correct.', exact=True)).to_be_visible()
                        expect(page.locator('#overview')).to_contain_text(f'{lesson_index + 1}/{question_total} quiz questions attempted')
                        page.get_by_role('button', name='Run supplemental concept check').click()
                        baseline = page.locator('.fixture-transcript').inner_text()
                        page.get_by_label('Fixture input:').select_option('perturbed')
                        page.get_by_role('button', name='Run supplemental concept check').click()
                        assert page.locator('.fixture-transcript').inner_text() != baseline
                        expect(page.locator('#overview')).to_contain_text('0/27 lessons self-reported complete')
                        # Test only self-report UI, then clear it; no actual lab claim.
                        completion = page.locator('section').filter(has=page.get_by_role('heading', name='Completion checklist', exact=True))
                        # Narrow to the direct section under main, not the outer desk.
                        completion = page.locator('#lesson > section').filter(has=page.get_by_role('heading', name='Completion checklist', exact=True))
                        for checkbox in completion.locator('input[type=checkbox]').all():
                            checkbox.check()
                        page.get_by_role('button', name='Save self-reported completion').click()
                        expect(page.locator('#overview')).to_contain_text('1/27 lessons self-reported complete')
                        page.reload()
                        expect(page.locator('#overview')).to_contain_text('1/27 lessons self-reported complete')
                        expect(page.get_by_text('Correct answer:', exact=False)).to_have_count(0)
                        expect(page.locator('#resume')).to_contain_text(lesson['title'])
                        expect(page.locator('#resume')).to_contain_text('Next:')
                        page.locator('#resume a').click()
                        expect(page.locator('#lesson').get_by_role('heading', name=lesson['title'], exact=True)).to_be_visible()
                        # Clear only completion for the next iteration while retaining question attempts.
                        page.evaluate("([key, id]) => {const state=JSON.parse(localStorage.getItem(key)); state.lessons[id].complete=false; localStorage.setItem(key,JSON.stringify(state));}", ['claude-foundations-progress-v1', lesson['id']])
                        page.reload()
                        expect(page.locator('#overview')).to_contain_text('0/27 lessons self-reported complete')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), lesson['id']
                    page.get_by_label('Search course').fill(lessons[0]['title'])
                    expect(page.locator('#search-results').get_by_role('link', name=lessons[0]['title'], exact=True)).to_be_visible()
                    with page.expect_download() as info:
                        page.get_by_role('button', name='Export browser progress').click()
                    exported = root / f'progress-{width}.json'; info.value.save_as(exported)
                    assert len(json.loads(exported.read_text())['lessons']) == len(lessons)
                    page.once('dialog', lambda dialog: dialog.accept()); page.get_by_role('button', name='Reset browser progress', exact=True).click()
                    expect(page.locator('#overview')).to_contain_text(f'0/{question_total} quiz questions attempted')
                    assert not errors, errors
                    assert not external, external
                    reports.append({'width': width, 'authored_lessons_exercised': len(lessons), 'authored_questions_total': question_total,
                                    'all_three_chunks': 'passed', 'main_steps_and_visible_expected': 'passed', 'keyboard_hints_prediction': 'passed',
                                    'first_question_wrong_retry_each_lesson': 'passed', 'supplemental_perturbations': 'passed',
                                    'progress_self_report_reload_export_reset': 'passed', 'external_requests': external, 'page_errors': errors})
                    context.close()
                browser.close()
        finally:
            server.shutdown(); server.server_close(); thread.join(timeout=3)
    print(json.dumps({'mode': 'real authored content in isolated temporary reader', 'editorial_or_live_acceptance': False,
                      'missing_specialized_main_lab_links': missing_main_links,
                      'browser': reports}, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
