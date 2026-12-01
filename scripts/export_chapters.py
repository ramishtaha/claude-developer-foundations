#!/usr/bin/env python3
"""Deterministic GitHub-readable exports; lesson.json remains the sole author source."""
import argparse
import html
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from course.content import load_lessons


def safe_markdown(text):
    """Keep code bytes readable; raw authored HTML outside code remains inert."""
    output, fence = [], None
    for line in str(text).splitlines():
        found = re.match(r'^\s*(`{3,}|~{3,})', line)
        if found:
            mark = found.group(1)
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence):
                fence = None
            output.append(line)
        elif fence is not None:
            output.append(line)
        else:
            parts = re.split(r'(`+[^`\n]+`+)', line)
            output.append(''.join(part if part.startswith('`') else part.replace('<', '&lt;').replace('>', '&gt;') for part in parts))
    return '\n'.join(output)


def chapter(lesson):
    lines = [f'# {lesson["id"]}. {lesson["title"]}', '',
             '<!-- GENERATED from lessons/' + lesson['id'] + '/lesson.json. DO NOT EDIT; run python scripts/export_chapters.py --write. -->', '',
             '[Course contents](../index.md) · [Study guide](../../STUDY-GUIDE.md) · [Provider boundaries](../../PROVIDERS.md)', '',
             f'**{lesson["module"]}** · Full chapter estimate: {lesson["estimated_minutes"]} minutes (not a deadline).', '',
             'Five-minute win: read an outcome, predict a result, inspect one trace. Core mission: roughly 15–25 minutes. Depth can wait; there is no fixed calendar or streak.', '']
    def heading(title, value=None):
        lines.extend(['## ' + title, ''])
        if value is not None:
            lines.extend([safe_markdown(value), ''])
    def bullets(values):
        for value in values:
            lines.append('- ' + safe_markdown(value))
        lines.append('')
    def reveal(title, value):
        lines.extend(['<details>', '<summary>' + html.escape(title) + '</summary>', '', safe_markdown(value), '', '</details>', ''])
    heading('Objectives'); bullets(lesson['objectives'])
    heading('Prerequisites')
    if lesson['prerequisites']:
        lines.extend([' · '.join(f'[{key}]({key}.md)' for key in lesson['prerequisites']), ''])
    else:
        lines.extend(['None.', ''])
    heading('Deep chapter', lesson['theory_markdown'])
    heading('Mental model', lesson['mental_model'])
    heading('Worked example', lesson['worked_example'])
    heading('Predict before revealing', lesson['prediction']['prompt'])
    reveal('Reveal prediction answer', lesson['prediction']['answer'] + '\n\n' + lesson['prediction']['explanation'])
    heading('Main lab — specialized workbench')
    lines.extend(['Run the following written commands yourself from the named directory. These are deterministic local engineering exercises, not model responses. The static reader never executes them.', ''])
    for i, step in enumerate(lesson['lab']['steps'], 1):
        lines.extend([f'### Step {i}', '', safe_markdown(step), ''])
    heading('Expected observations and checkpoints', lesson['lab']['expected_observation'])
    heading('Transfer limits', lesson['lab']['transfer_note'])
    heading('Independent exercises')
    for i, exercise in enumerate(lesson['exercises'], 1):
        lines.extend([f'### Exercise {i}', '', safe_markdown(exercise['prompt']), ''])
        for j, hint in enumerate(exercise['hints'], 1):
            reveal(f'Exercise {i} — hint {j}', hint)
        reveal(f'Exercise {i} — solution and reasoning', exercise['solution'] + '\n\n' + exercise['explanation'])
    heading('Quiz — attempt before revealing')
    lines.extend(['Public-source answers are concealed for learning, not secured. Choose all correct options; these scores are not official exam scores.', ''])
    for i, question in enumerate(lesson['quiz'], 1):
        lines.extend([f'### Question {i}: {question["id"]}', '', safe_markdown(question['stem']), ''])
        for j, option in enumerate(question['options'], 1):
            lines.append(f'{j}. {safe_markdown(option)}')
        lines.append('')
        answer = 'Correct selections: ' + ', '.join(str(index + 1) for index in question['correct']) + '\n\n' + question['explanation']
        for j, reason in enumerate(question['distractor_explanations'], 1):
            if reason:
                answer += f'\n\nOption {j}: {reason}'
        reveal(f'Question {i} — answer and distractor reasoning', answer)
    heading('Supplemental concept check — not the main lab')
    lines.extend([f'The browser also offers `{lesson["lab"]["lab_id"]}` with baseline/perturbed authored inputs. It does not execute the workbench or complete the main lab. No model request or spend.', ''])
    heading('Retrieval practice'); bullets(lesson['retrieval_prompts'])
    heading('Completion checklist — self-reported'); bullets(lesson['completion_checklist'])
    lines.extend(['Stop when you can explain the evidence; leave one concrete next action. Completion is not certification or live verification.', ''])
    heading('Sources')
    for source in lesson['sources']:
        lines.append(f'- [{source["id"]}: {safe_markdown(source["title"])}]({source["url"]})')
    lines.append('')
    for source in lesson['sources']:
        lines.append(f'[{source["id"]}]: {source["url"]}')
    lines.extend(['', f'Next: [{lesson["next"]}]({lesson["next"]}.md)' if lesson['next'] else 'End of this path.', ''])
    return '\n'.join(lines)


def sync(lessons, output, *, write=False):
    output = Path(output)
    expected = {f'lessons/{lesson["id"]}.md': chapter(lesson) for lesson in lessons}
    index = ['# Course contents', '', '<!-- GENERATED; edit lesson.json, not this index. -->', '',
             '[Start here](../README.md) · [Study guide](../STUDY-GUIDE.md) · [Exam coverage status](../EXAM-COVERAGE.md)', '',
             f'{len(lessons)} authored chapters. Original self-study material; not an official credential.', '']
    for lesson in lessons:
        index.append(f'- [{lesson["id"]}. {lesson["title"]}](lessons/{lesson["id"]}.md) — {lesson["module"]}')
    expected['index.md'] = '\n'.join(index) + '\n'
    stale = []
    for relative, content in expected.items():
        path = output / relative
        if not path.exists() or path.read_text(encoding='utf-8') != content:
            if write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding='utf-8')
            else:
                stale.append(relative)
    extras = set(path.relative_to(output).as_posix() for path in (output / 'lessons').glob('*.md')) - set(expected)
    stale.extend(sorted(extras))
    return stale


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate read-only Markdown exports; default checks for staleness')
    args = parser.parse_args(argv)
    lessons = load_lessons(ROOT)
    stale = sync(lessons, ROOT / 'docs', write=args.write)
    if stale:
        print('Stale/generated chapter mismatch: ' + ', '.join(stale), file=sys.stderr)
        print('Run python scripts/export_chapters.py --write; do not hand-edit generated chapters.', file=sys.stderr)
        return 1
    print(f'{"Generated" if args.write else "Verified current"} {len(lessons)} Markdown chapters and contents index.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
