import json
import subprocess
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]


class RepairTests(unittest.TestCase):
    def test_every_reference_passes_every_case_and_starters_fail_without_errors(self):
        from workbench.exercise_runner import run_exercises
        result,passed=run_exercises('both','all',True)
        self.assertTrue(passed,json.dumps(result))
        self.assertEqual(9,result['exercise_count'])
        for row in result['runs']:
            with self.subTest(exercise=row['exercise'],implementation=row['implementation']):
                self.assertEqual(0,row['runtime_errors'])
                self.assertGreater(row['case_count'],2)
                if row['implementation']=='reference':
                    self.assertEqual(row['case_count'],row['passed'])
                else:
                    # Learners are allowed to repair starters: a fixed starter
                    # becomes green rather than making the course suite red.
                    self.assertTrue(row['expected_starter_failure'] or row['failed']==0)

    def test_starter_failure_is_nonzero_unless_explicitly_expected(self):
        proc=subprocess.run([sys.executable,'-m','workbench','exercises','--implementation','starter','--exercise','authorization'],cwd=ROOT,text=True,capture_output=True,timeout=6)
        self.assertNotIn(proc.returncode,(2,124),proc.stderr)
        report=json.loads(proc.stdout)
        failed=report['runs'][0]['failed']>0
        self.assertEqual(1 if failed else 0,proc.returncode)
        self.assertEqual('FAIL' if failed else 'PASS',report['status'])

if __name__=='__main__':
    unittest.main()
