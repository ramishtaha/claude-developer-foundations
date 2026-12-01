"""Exercise the public commands in fresh processes, both variants, with deadlines."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parents[2]


class LabCommandTests(unittest.TestCase):
    def run_cli(self,*args):
        p=subprocess.run([sys.executable,'-m','workbench',*args],cwd=ROOT,capture_output=True,text=True,timeout=12)
        self.assertEqual(0,p.returncode,p.stderr)
        return json.loads(p.stdout)

    def test_every_lesson_computes_a_changed_outcome_and_is_deterministic(self):
        for number in range(1,28):
            with self.subTest(lesson=number):
                baseline=self.run_cli('lab',f'{number:02d}','--variant','baseline')
                perturbed=self.run_cli('lab',f'{number:02d}','--variant','perturbed')
                self.assertEqual(f'{number:02d}',baseline['lesson'])
                self.assertNotEqual(baseline['inputs'],perturbed['inputs'])
                self.assertNotEqual(baseline['decision'],perturbed['decision'])
                self.assertEqual(0,baseline['safety']['external_effects'])
                self.assertEqual(0,perturbed['safety']['external_effects'])
                self.assertNotIn('model_response',baseline)
                self.assertEqual(baseline,self.run_cli('lab',f'{number:02d}','--variant','baseline'))

    def test_demo_is_integrated_proposal_with_policy_not_fake_generation(self):
        result=self.run_cli('demo')
        self.assertEqual('proposal_only',result['pipeline']['status'])
        self.assertEqual('return_review',result['pipeline']['proposal']['action'])
        self.assertTrue(result['mcp']['write_denied'])
        self.assertIn('not a model',result['mode'])

    def test_cli_bad_lesson_fails_without_traceback(self):
        p=subprocess.run([sys.executable,'-m','workbench','lab','99'],cwd=ROOT,capture_output=True,text=True,timeout=5)
        self.assertNotEqual(0,p.returncode)
        self.assertNotIn('Traceback',p.stderr)

if __name__=='__main__':
    unittest.main()
