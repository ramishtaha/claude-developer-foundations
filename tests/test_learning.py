import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from test_content import sample


class LearningTests(unittest.TestCase):
    def test_progress_quiz_requires_submission_and_persists(self):
        self.assertIsNotNone(importlib.util.find_spec('course.learning'), 'learning engine missing')
        from course.learning import Progress, quiz
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'progress.json'
            progress = Progress(path)
            output = io.StringIO()
            answers = iter(['invalid', '2'])
            def answer(prompt):
                self.assertNotIn('Correct answer:', output.getvalue())
                return next(answers)
            result = quiz(sample(), progress, answer, output)
            self.assertEqual(result, (1, 1))
            self.assertIn('Correct answer: 2', output.getvalue())
            self.assertEqual(Progress(path).data['lessons']['test']['quiz']['score'], 1)
            exported = io.StringIO()
            progress.export(exported)
            self.assertEqual(json.loads(exported.getvalue()), progress.data)
            progress.reset()
            self.assertEqual(Progress(path).data, {'version': 1, 'lessons': {}})

    def test_interrupted_quiz_does_not_record_completion(self):
        from course.learning import Progress, quiz
        with tempfile.TemporaryDirectory() as tmp:
            progress = Progress(Path(tmp) / 'p.json')
            def interrupt(prompt):
                raise EOFError
            with self.assertRaises(EOFError):
                quiz(sample(), progress, interrupt, io.StringIO())
            self.assertFalse(progress.data['lessons'])

    def test_corrupt_progress_is_not_overwritten(self):
        from course.learning import Progress
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'p.json'
            path.write_text('not json')
            with self.assertRaises(ValueError):
                Progress(path)
            self.assertEqual(path.read_text(), 'not json')
