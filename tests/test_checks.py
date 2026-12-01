import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CheckTests(unittest.TestCase):
    def test_release_rejects_supplemental_steps_as_main_lab(self):
        spec = importlib.util.spec_from_file_location('checks', ROOT / 'scripts' / 'check.py')
        checks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checks)
        lesson = {'id': '01', 'lab': {'steps': ['Run the supplemental browser check.']}}
        self.assertEqual(len(checks.main_lab_errors([lesson])), 1)
        lesson['lab']['steps'] = ['Run python -m workbench lab 01 --variant baseline from repository root.',
                                 'Change python -m workbench lab 01 --variant perturbed; compare evidence.']
        self.assertEqual(checks.main_lab_errors([lesson]), [])

    def test_safety_scan_rejects_eval_shell_and_realistic_secret(self):
        path = ROOT / 'scripts' / 'check.py'
        self.assertTrue(path.exists(), 'check runner missing')
        spec = importlib.util.spec_from_file_location('checks', path)
        checks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checks)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / 'src' / 'bad.py'
            target.parent.mkdir()
            target.write_text('eval(user)\nsubprocess.run(user, shell=True)\n')
            errors = checks.safety_scan(root)
            self.assertGreaterEqual(len(errors), 2)
            target.write_text('value = 1\n')
            self.assertEqual(checks.safety_scan(root), [])
            target.write_text('token = ' + repr('ghp_' + 'a' * 36) + '\n')
            errors = checks.safety_scan(root)
            self.assertEqual(len(errors), 1)
            self.assertIn('redacted', errors[0])
            self.assertNotIn('a' * 36, errors[0])
            target.write_text('value = 1\n')
            (root / 'research').mkdir()
            for target in [root / 'README.md', root / 'research' / 'evidence.md']:
                target.write_text('canary ' + 'ghp_' + 'b' * 36)
            self.assertEqual(len(checks.safety_scan(root)), 2)
