"""WB-02: pure option preflight + real clean-child checks, never SDK/API calls."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]


class AuditAgentIsolationTests(unittest.TestCase):
    def test_source_options_have_empty_strict_mcp_and_disabled_memory(self):
        from examples.agent_worker import option_values
        args=argparse.Namespace(model='unexecuted-test-model',max_output_tokens=64,max_budget_usd=0.01)
        with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as root:
            values=option_values(args,Path(root))
            self.assertEqual({},values['mcp_servers'])
            self.assertIs(True,values['strict_mcp_config'])
            self.assertEqual([],values['setting_sources'])
            self.assertEqual([],values['tools'])
            self.assertEqual([],values['plugins'])
            settings=json.loads(values['settings'])
            self.assertIs(False,settings['autoMemoryEnabled'])
            self.assertIs(True,settings['disableClaudeAiConnectors'])

    def test_environment_uses_allowlist_and_relocated_home_config(self):
        from examples.agent_worker import isolated_environment
        # Deliberately public test markers, not real keys or credentials.
        ambient={'PATH':'/attacker/bin','HOME':'/ambient/home','CLAUDE_CONFIG_DIR':'/ambient/config',
                 'CLAUDE_CODE_USE_VERTEX':'1','ANTHROPIC_BASE_URL':'https://invalid.example',
                 'CLAUDE_CODE_OAUTH_TOKEN':'PUBLIC_TEST_MARKER','AWS_PROFILE':'ambient',
                 'HTTP_PROXY':'https://invalid.example','PYTHONPATH':'/ambient/python'}
        with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as root:
            env=isolated_environment(Path(root),128,ambient)
            self.assertEqual(os.defpath,env['PATH'])
            self.assertTrue(Path(env['HOME']).is_relative_to(Path(root)))
            self.assertTrue(Path(env['CLAUDE_CONFIG_DIR']).is_relative_to(Path(root)))
            self.assertEqual('1',env['CLAUDE_CODE_DISABLE_AUTO_MEMORY'])
            self.assertEqual('https://api.anthropic.com',env['ANTHROPIC_BASE_URL'])
            for key in ('CLAUDE_CODE_USE_VERTEX','CLAUDE_CODE_OAUTH_TOKEN','AWS_PROFILE','HTTP_PROXY','PYTHONPATH','ANTHROPIC_API_KEY'):
                self.assertNotIn(key,env)

    def test_real_preflight_child_never_imports_sdk_and_cleans_temporary_state(self):
        env=dict(os.environ)
        env.update({'CLAUDE_CODE_USE_VERTEX':'1','CLAUDE_CODE_OAUTH_TOKEN':'PUBLIC_TEST_MARKER',
                    'CLAUDE_CONFIG_DIR':'/ambient/config','ANTHROPIC_BASE_URL':'https://invalid.example',
                    'HTTP_PROXY':'https://invalid.example','PYTHONPATH':'/ambient/python'})
        proc=subprocess.run([sys.executable,'-m','examples.agent_worker','--check-isolation'],cwd=ROOT,env=env,text=True,capture_output=True,timeout=8)
        self.assertEqual(0,proc.returncode,proc.stderr)
        report=json.loads(proc.stdout)
        self.assertEqual('ISOLATION_PREFLIGHT',report['status'])
        self.assertTrue(report['checks'])
        self.assertTrue(all(report['checks'].values()),report)
        self.assertTrue(report['temporary_state_removed'])
        self.assertFalse(report['sdk_imported'])
        self.assertFalse(report['sdk_executed'])
        self.assertEqual(0,report['paid_calls'])
        self.assertNotIn('PUBLIC_TEST_MARKER',proc.stdout+proc.stderr)

if __name__=='__main__':
    unittest.main()
