"""Safety acceptance for optional examples, without importing any optional SDK."""
import json
import subprocess
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]


class OptionalExampleTests(unittest.TestCase):
    def test_both_examples_default_to_no_network_and_no_sdk_import(self):
        for module in ('examples.native_messages','examples.agent_worker'):
            with self.subTest(module=module):
                p=subprocess.run([sys.executable,'-m',module],cwd=ROOT,text=True,capture_output=True,timeout=5)
                self.assertEqual(0,p.returncode,p.stderr)
                report=json.loads(p.stdout)
                self.assertEqual('SKIP_LIVE',report['status'])
                self.assertFalse(report['sdk_executed'])
                self.assertEqual(0,report['paid_calls'])

    def test_live_mode_requires_model_and_rejects_large_budgets_before_sdk_import(self):
        for module in ('examples.native_messages','examples.agent_worker'):
            p=subprocess.run([sys.executable,'-m',module,'--live','--max-output-tokens','999999'],cwd=ROOT,text=True,capture_output=True,timeout=5)
            self.assertNotEqual(0,p.returncode)
            self.assertNotIn('Traceback',p.stderr)

    def test_extension_hook_is_real_subprocess_and_fail_closed(self):
        for payload in ('{"tool_name":"Bash","tool_input":{"command":"echo not executed"}}','broken'):
            p=subprocess.run([sys.executable,'-m','workbench.extension_guard'],input=payload,cwd=ROOT,text=True,capture_output=True,timeout=5)
            self.assertEqual(0,p.returncode,p.stderr)
            self.assertEqual('deny',json.loads(p.stdout)['hookSpecificOutput']['permissionDecision'])

if __name__=='__main__':
    unittest.main()
