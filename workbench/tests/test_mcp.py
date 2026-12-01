import json
import subprocess
import sys
import unittest
from pathlib import Path
from workbench.core import Fault

ROOT=Path(__file__).resolve().parents[2]


class MCPTests(unittest.TestCase):
    def test_actual_subprocess_initializes_discovers_calls_and_denies_write(self):
        from workbench.mcp_client import roundtrip
        result=roundtrip('M-1001')
        self.assertEqual('2025-11-25',result['protocol_revision'])
        self.assertEqual('Meridian desk lamp',result['order']['item'])
        self.assertEqual([1,2,3,4,5,6],result['response_ids'])
        self.assertTrue(result['write_denied'])
        self.assertEqual('tools/list',result['requests'][2]['method'])
        self.assertTrue(result['process_exited'])
        missing=roundtrip('M-9999')
        self.assertTrue(missing['tool_error'])
        self.assertIsNone(missing['order'])

    def test_wire_rejects_preinitialize_and_malformed_without_crash(self):
        wire='not json\n'+json.dumps({'jsonrpc':'2.0','id':7,'method':'tools/list'})+'\n'
        proc=subprocess.run([sys.executable,'-m','workbench.mcp_server'],input=wire,text=True,capture_output=True,cwd=ROOT,timeout=5)
        self.assertEqual(0,proc.returncode)
        replies=[json.loads(line) for line in proc.stdout.splitlines()]
        self.assertEqual(-32700,replies[0]['error']['code'])
        self.assertEqual(-32002,replies[1]['error']['code'])
        self.assertEqual('',proc.stderr)

    def test_protocol_validator_rejects_batch_boolean_ids_and_mixed_result(self):
        from workbench.mcp_common import validate_rpc
        good={'jsonrpc':'2.0','id':3,'method':'tools/list','params':{}}
        self.assertEqual('request',validate_rpc(good))
        for bad in ([good],dict(good,id=True),{'jsonrpc':'2.0','id':3,'result':{},'error':{}}):
            with self.subTest(bad=bad),self.assertRaises(Fault):
                validate_rpc(bad)

if __name__ == '__main__':
    unittest.main()
