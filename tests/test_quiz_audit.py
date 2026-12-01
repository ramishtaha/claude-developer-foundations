from pathlib import Path
import importlib.util
import unittest
from test_content import sample


class QuizAuditTests(unittest.TestCase):
    def test_counts_actual_correct_positions_and_option_lengths(self):
        path = Path(__file__).resolve().parents[1] / 'scripts' / 'quiz_audit.py'
        self.assertTrue(path.exists(), 'quiz audit missing')
        spec = importlib.util.spec_from_file_location('quiz_audit', path)
        audit = importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
        lesson = sample()
        report = audit.summarize([lesson])
        self.assertEqual(report['questions'], 1)
        self.assertEqual(report['correct_index_counts'], {'1': 1})
        self.assertEqual(report['correct_uniquely_longest_by_10_chars'], 0)
