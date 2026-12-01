import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


def sample():
    """Test-only synthetic schema data; never published as course content."""
    return dict(id='test', title='Schema test', module='Tests', estimated_minutes=5,
                objectives=['Test'], prerequisites=[], theory_markdown='Test-only theory',
                mental_model='Test', worked_example='Test',
                prediction=dict(prompt='Predict', answer='Test', explanation='Test'),
                exercises=[dict(prompt='Exercise', hints=['Hint'], solution='Test', explanation='Test')],
                quiz=[dict(id='q', stem='Choose', options=['A', 'B'], correct=[1],
                           explanation='B', distractor_explanations=['Not A', ''])],
                lab=dict(kind='offline', lab_id='budget-cap', steps=['Predict'],
                         expected_observation='Test', transfer_note='Simulation'),
                retrieval_prompts=['Recall'], completion_checklist=['Check'],
                sources=[dict(id='docs', url='https://example.org/docs', title='Test URL')], next=None)


class ContentTests(unittest.TestCase):
    def test_content_contract(self):
        self.assertIsNotNone(importlib.util.find_spec('course'), 'course package missing')
        from course.content import validate_lesson, ContentError
        validate_lesson(sample())
        for field, value in [('estimated_minutes', True), ('next', '../x'),
                             ('sources', [dict(id='s', url='javascript:alert(1)', title='x')]),
                             ('lab', dict(kind='live')), ('unexpected', 'x')]:
            broken = sample()
            broken[field] = value
            with self.subTest(field=field), self.assertRaises(ContentError):
                validate_lesson(broken)
        for update in [dict(correct=[2]), dict(correct=[1, 1]), dict(options=['A', 'A']),
                       dict(distractor_explanations=['', ''])]:
            broken = sample()
            broken['quiz'][0].update(update)
            with self.subTest(update=update), self.assertRaises(ContentError):
                validate_lesson(broken)

    def test_source_urls_reject_embedded_controls_or_space(self):
        from course.content import validate_lesson, ContentError
        for url in ['https://example.org/with space', 'https://example.org/\npath', 'https://example.org:bad/path']:
            lesson = sample()
            lesson['sources'][0]['url'] = url
            with self.subTest(url=url), self.assertRaises(ContentError):
                validate_lesson(lesson)

    def test_prompts_are_unique_across_course(self):
        from course.content import load_lessons, ContentError
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for lesson_id in ['one', 'two']:
                lesson = sample()
                lesson['id'] = lesson_id
                path = root / 'lessons' / lesson_id / 'lesson.json'
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps(lesson))
            with self.assertRaises(ContentError):
                load_lessons(root)

    def test_lesson_tree_cannot_escape_through_directory_symlink(self):
        from course.content import load_lessons, ContentError
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'repo'
            root.mkdir()
            outside = Path(tmp) / 'outside'
            target = outside / 'test' / 'lesson.json'
            target.parent.mkdir(parents=True)
            target.write_text(json.dumps(sample()))
            (root / 'lessons').symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ContentError):
                load_lessons(root)

    def test_tree_references_and_duplicate_keys(self):
        from course.content import load_lessons, ContentError
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaises(ContentError):
                load_lessons(root)
            self.assertEqual(load_lessons(root, allow_empty=True), [])
            target = root / 'lessons' / 'test' / 'lesson.json'
            target.parent.mkdir(parents=True)
            target.write_text(json.dumps(sample()))
            self.assertEqual(len(load_lessons(root)), 1)
            bad = sample()
            bad['prerequisites'] = ['missing']
            target.write_text(json.dumps(bad))
            with self.assertRaises(ContentError):
                load_lessons(root)
            bad['prerequisites'] = ['test']
            target.write_text(json.dumps(bad))
            with self.assertRaises(ContentError):
                load_lessons(root)
            target.write_text('{"id":"test","id":"test"}')
            with self.assertRaises(ContentError):
                load_lessons(root)
