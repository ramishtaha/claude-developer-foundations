"""Strict dependency-free lesson validation; see CONTENT-SCHEMA.md."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ID = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
LAB_IDS = ('message-boundary', 'tool-allowlist', 'budget-cap', 'evidence-check')


class ContentError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ContentError(message)


def text(value):
    require(isinstance(value, str) and bool(value.strip()), 'expected nonempty string')


def identifier(value):
    require(isinstance(value, str) and ID.fullmatch(value) is not None, 'invalid ID')


def keys(obj, names):
    require(isinstance(obj, dict) and set(obj) == set(names.split()), f'expected keys: {names}')


def strings(value, nonempty=True):
    require(isinstance(value, list) and (bool(value) or not nonempty), 'expected string array')
    for item in value:
        text(item)


def validate_lesson(lesson):
    keys(lesson, 'id title module estimated_minutes objectives prerequisites theory_markdown mental_model worked_example prediction exercises quiz lab retrieval_prompts completion_checklist sources next')
    identifier(lesson['id'])
    for name in ('title', 'module', 'theory_markdown', 'mental_model', 'worked_example'):
        text(lesson[name])
    minutes = lesson['estimated_minutes']
    require(type(minutes) is int and 1 <= minutes <= 480, 'invalid estimated_minutes')
    for name in ('objectives', 'retrieval_prompts', 'completion_checklist'):
        strings(lesson[name])
    strings(lesson['prerequisites'], nonempty=False)
    for value in lesson['prerequisites']:
        identifier(value)
    require(len(set(lesson['prerequisites'])) == len(lesson['prerequisites']), 'duplicate prerequisites')
    if lesson['next'] is not None:
        identifier(lesson['next'])
    keys(lesson['prediction'], 'prompt answer explanation')
    for value in lesson['prediction'].values():
        text(value)
    require(isinstance(lesson['exercises'], list) and bool(lesson['exercises']), 'missing exercises')
    prompts = set()
    for exercise in lesson['exercises']:
        keys(exercise, 'prompt hints solution explanation')
        for name in ('prompt', 'solution', 'explanation'):
            text(exercise[name])
        strings(exercise['hints'])
        require(exercise['prompt'] not in prompts, 'duplicate exercise prompt')
        prompts.add(exercise['prompt'])
    require(isinstance(lesson['quiz'], list) and bool(lesson['quiz']), 'missing quiz')
    ids, stems = set(), set()
    for q in lesson['quiz']:
        keys(q, 'id stem options correct explanation distractor_explanations')
        identifier(q['id'])
        require(q['id'] not in ids, 'duplicate quiz ID')
        ids.add(q['id'])
        text(q['stem'])
        require(q['stem'] not in stems, 'duplicate quiz stem')
        stems.add(q['stem'])
        text(q['explanation'])
        strings(q['options'])
        n = len(q['options'])
        require(2 <= n <= 8 and len(set(q['options'])) == n, 'invalid quiz options')
        correct = q['correct']
        require(isinstance(correct, list) and bool(correct), 'invalid correct indices')
        require(all(type(i) is int and 0 <= i < n for i in correct), 'index out of bounds')
        require(len(set(correct)) == len(correct), 'duplicate correct index')
        explanations = q['distractor_explanations']
        require(isinstance(explanations, list) and len(explanations) == n, 'distractor array length')
        for i, explanation in enumerate(explanations):
            require(isinstance(explanation, str), 'invalid distractor explanation')
            if i in correct:
                require(explanation == '', 'correct option needs empty distractor explanation')
            else:
                text(explanation)
    lab = lesson['lab']
    keys(lab, 'kind lab_id steps expected_observation transfer_note')
    require(lab['kind'] == 'offline' and lab['lab_id'] in LAB_IDS, 'unknown offline fixture')
    strings(lab['steps'])
    text(lab['expected_observation'])
    text(lab['transfer_note'])
    require(isinstance(lesson['sources'], list) and bool(lesson['sources']), 'missing sources')
    source_ids = set()
    for source in lesson['sources']:
        keys(source, 'id url title')
        identifier(source['id'])
        require(source['id'] not in source_ids, 'duplicate source ID')
        source_ids.add(source['id'])
        text(source['title'])
        text(source['url'])
        try:
            url = urlsplit(source['url'])
            valid = (url.scheme == 'https' and bool(url.hostname) and not url.username and not url.password
                     and not any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in source['url'])
                     and (url.port is None or 1 <= url.port <= 65535))
        except ValueError:
            valid = False
        require(valid, 'source must be an absolute HTTPS URL without credentials')
    return lesson


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f'duplicate JSON key: {key}')
        obj[key] = value
    return obj


def load_lessons(root, allow_empty=False):
    root = Path(root)
    require(not (root / 'lessons').is_symlink(), 'lesson tree must not be a symlink')
    lessons = []
    for path in sorted((root / 'lessons').glob('*/lesson.json')):
        require(not path.is_symlink() and not path.parent.is_symlink(), 'symlink lessons are not accepted')
        try:
            require(path.stat().st_size <= 2_000_000, 'lesson exceeds 2 MB')
            lesson = validate_lesson(json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_object))
            require(lesson['id'] == path.parent.name, 'lesson ID differs from directory')
            lessons.append(lesson)
        except (OSError, UnicodeError, ValueError) as exc:
            raise ContentError(f'{path}: {exc}') from exc
    require(bool(lessons) or allow_empty, 'no lessons found (foundation only: use --allow-empty)')
    by_id = {lesson['id']: lesson for lesson in lessons}
    require(len(by_id) == len(lessons), 'duplicate lesson ID')
    course_stems, course_exercises = set(), set()
    for lesson in lessons:
        for question in lesson['quiz']:
            require(question['stem'] not in course_stems, 'duplicate quiz stem across course')
            course_stems.add(question['stem'])
        for exercise in lesson['exercises']:
            require(exercise['prompt'] not in course_exercises, 'duplicate exercise prompt across course')
            course_exercises.add(exercise['prompt'])
        for target in lesson['prerequisites'] + ([lesson['next']] if lesson['next'] else []):
            require(target in by_id, f'{lesson["id"]}: missing referenced lesson {target}')
    visited, active = set(), set()
    def visit(key):
        require(key not in active, 'prerequisite cycle')
        if key in visited:
            return
        active.add(key)
        for prerequisite in by_id[key]['prerequisites']:
            visit(prerequisite)
        active.remove(key)
        visited.add(key)
    for key in by_id:
        visit(key)
    return lessons
