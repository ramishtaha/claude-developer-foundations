import importlib.util
import unittest


class LabTests(unittest.TestCase):
    def test_deterministic_perturbations_are_labelled_simulations(self):
        self.assertIsNotNone(importlib.util.find_spec('course.labs'), 'lab engine missing')
        from course.labs import run_lab
        from course.content import LAB_IDS
        for lab_id in LAB_IDS:
            baseline = run_lab(lab_id, 'baseline')
            changed = run_lab(lab_id, 'perturbed')
            self.assertEqual(baseline, run_lab(lab_id, 'baseline'))
            self.assertIn('SIMULATED', baseline)
            self.assertNotEqual(baseline, changed)
        with self.assertRaises(ValueError):
            run_lab('../command', 'baseline')
        with self.assertRaises(ValueError):
            run_lab('budget-cap', 'execute')
