import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from test_content import sample

ROOT = Path(__file__).resolve().parents[1]


class InterfaceTests(unittest.TestCase):
    def test_cli_validate_quiz_lab_and_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / 'lessons' / 'test' / 'lesson.json'
            target.parent.mkdir(parents=True)
            target.write_text(json.dumps(sample()))
            def cli(*args, data=None):
                return subprocess.run([sys.executable, '-m', 'course', '--root', str(root), *args],
                                      input=data, text=True, capture_output=True, timeout=10)
            import shutil
            shutil.copytree(ROOT / 'web', root / 'web')
            (root / 'web' / 'app.js').write_text('// Custom course-root assets\n')
            built = cli('build')
            self.assertEqual(built.returncode, 0, built.stderr)
            self.assertTrue((root / 'site' / 'index.html').exists())
            self.assertEqual((root / 'site' / 'app.js').read_text(), '// Custom course-root assets\n')
            result = cli('validate')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('1 lesson', result.stdout)
            self.assertEqual(cli('quiz', 'test', data='2\n').returncode, 0)
            self.assertEqual(cli('lab', 'test', '--variant', 'perturbed').returncode, 0)
            exported = cli('progress', 'export')
            self.assertIn('quiz', json.loads(exported.stdout)['lessons']['test'])
            self.assertNotEqual(cli('progress', 'reset').returncode, 0)
            self.assertEqual(cli('progress', 'reset', '--yes').returncode, 0)

    def test_cli_corrupt_progress_can_be_backed_up_and_explicitly_reset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / '.course-progress' / 'progress.json'
            path.parent.mkdir()
            raw = b'{broken progress bytes\xff'
            path.write_bytes(raw)
            base = [sys.executable, '-m', 'course', '--root', str(root), 'progress']
            backup = root / 'raw-backup.bin'
            result = subprocess.run(base + ['backup-raw', '--output', str(backup)], text=True, capture_output=True, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(backup.read_bytes(), raw)
            denied = subprocess.run(base + ['reset'], text=True, capture_output=True, timeout=10)
            self.assertNotEqual(denied.returncode, 0)
            self.assertEqual(path.read_bytes(), raw)
            reset = subprocess.run(base + ['reset', '--yes'], text=True, capture_output=True, timeout=10)
            self.assertEqual(reset.returncode, 0, reset.stderr)
            self.assertEqual(json.loads(path.read_text()), {'version': 1, 'lessons': {}})

    def test_cli_read_exposes_all_material_without_default_spoilers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            lesson = sample()
            lesson['objectives'] = ['OBJECTIVE_MARKER']
            lesson['prediction'] = dict(prompt='PREDICTION_PROMPT', answer='PREDICTION_ANSWER', explanation='PREDICTION_REASON')
            lesson['exercises'] = [dict(prompt='EXERCISE_PROMPT', hints=['HINT_MARKER'], solution='SOLUTION_MARKER', explanation='SOLUTION_REASON')]
            lesson['retrieval_prompts'] = ['RECALL_MARKER']
            lesson['completion_checklist'] = ['CHECKLIST_MARKER']
            lesson['sources'][0]['url'] = 'https://example.org/unique-source-marker'
            target = root / 'lessons' / 'test' / 'lesson.json'
            target.parent.mkdir(parents=True)
            target.write_text(json.dumps(lesson))
            command = [sys.executable, '-m', 'course', '--root', str(root), 'read', 'test']
            result = subprocess.run(command, text=True, capture_output=True, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            for marker in ['OBJECTIVE_MARKER', 'PREDICTION_PROMPT', 'EXERCISE_PROMPT', 'RECALL_MARKER', 'CHECKLIST_MARKER', 'unique-source-marker']:
                self.assertIn(marker, result.stdout)
            for marker in ['PREDICTION_ANSWER', 'HINT_MARKER', 'SOLUTION_MARKER']:
                self.assertNotIn(marker, result.stdout)
            interactive = subprocess.run(command + ['--interactive'], input='predict\nhint 1\nsolution 1\nquit\n', text=True, capture_output=True, timeout=10)
            self.assertEqual(interactive.returncode, 0, interactive.stderr)
            for marker in ['PREDICTION_ANSWER', 'PREDICTION_REASON', 'HINT_MARKER', 'SOLUTION_MARKER', 'SOLUTION_REASON']:
                self.assertIn(marker, interactive.stdout)

    def test_reader_generation_escapes_html_and_contains_both_labs(self):
        self.assertIsNotNone(importlib.util.find_spec('course.reader'), 'reader missing')
        from course.reader import build_reader
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            lesson = sample()
            lesson['theory_markdown'] = '<script>alert(1)</script> & theory'
            output = root / 'site'
            build_reader([lesson], output, ROOT / 'web')
            page = (output / 'index.html').read_text()
            self.assertNotIn('<script>alert(1)</script>', page)
            self.assertIn('http-equiv="Content-Security-Policy"', page)
            self.assertIn('aria-live', page)
            self.assertIn('app.js', page)
            data = json.loads((output / 'course.json').read_text())
            self.assertEqual(len(data['lessons']), 1)
            self.assertIn('perturbed', data['fixtures']['budget-cap'])
            self.assertEqual((output / 'app.js').read_text(), (ROOT / 'web' / 'app.js').read_text())
