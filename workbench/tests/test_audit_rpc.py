"""WB-04: shared validation consumes actual server-emitted null-ID errors."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from workbench.core import Fault
from workbench.mcp_common import validate_rpc

ROOT=Path(__file__).resolve().parents[2]


class AuditRPCErrorTests(unittest.TestCase):
    def test_actual_server_parse_error_is_a_valid_shared_response(self):
        proc=subprocess.run([sys.executable,'-m','workbench.mcp_server'],cwd=ROOT,input='not json\n',text=True,capture_output=True,timeout=5)
        self.assertEqual(0,proc.returncode,proc.stderr)
        reply=json.loads(proc.stdout)
        self.assertIsNone(reply['id'])
        self.assertEqual(-32700,reply['error']['code'])
        self.assertEqual('response',validate_rpc(reply))

    def test_null_id_only_allowed_for_wellformed_error_responses(self):
        good={'jsonrpc':'2.0','id':None,'error':{'code':-32600,'message':'Invalid Request'}}
        self.assertEqual('response',validate_rpc(good))
        for bad in ({'jsonrpc':'2.0','id':None,'method':'tools/list'},
                    {'jsonrpc':'2.0','id':None,'result':{}},
                    dict(good,id=True),dict(good,error=None),
                    dict(good,error={'code':True,'message':'bad'}),
                    dict(good,error={'code':-32700,'message':7})):
            with self.subTest(bad=bad),self.assertRaises(Fault):
                validate_rpc(bad)

if __name__=='__main__':
    unittest.main()
