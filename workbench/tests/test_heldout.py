"""Adversarial acceptance beyond the guided lab inputs."""
import json
import unittest
from workbench.core import Fault, fixture


class HeldoutTests(unittest.TestCase):
    def test_ticket_cannot_supply_its_own_authenticated_identity(self):
        from workbench.core import triage,workflow
        ticket=dict(fixture('tickets.json')[0],customer_id='C-200',order_id='M-1002',topic='shipping')
        self.assertEqual('denied',triage(ticket)['status'])
        self.assertEqual('denied',workflow(ticket)['status'])
        self.assertEqual('proposal_only',triage(ticket,principal_id='C-200')['status'])

    def test_malformed_history_root_is_safe_fault_not_python_error(self):
        from workbench.integration import validate_messages
        for value in ([7],[None],{},[],[{'role':'user','content':[None]}]):
            with self.subTest(value=value),self.assertRaises(Fault):
                validate_messages(value)

    def test_multiline_sse_data_fields_and_comments_really_parse(self):
        from workbench.integration import sse_events
        wire=b': keepalive\r\nevent: ping\r\ndata: {"type":\r\ndata: "ping"}\r\n\r\n'
        self.assertEqual([{'type':'ping'}],list(sse_events([wire[:11],wire[11:]])))

    def test_stream_refusal_and_decreasing_usage_fail_closed(self):
        from workbench.integration import parse_stream
        from workbench.tests.test_integration import complete_events,sse_bytes
        events=complete_events()
        events[-3]['delta']['stop_reason']='max_tokens'
        with self.assertRaises(Fault):
            parse_stream([sse_bytes(events)])
        events=complete_events()
        events[-2]['usage']['output_tokens']=2
        with self.assertRaises(Fault):
            parse_stream([sse_bytes(events)])

    def test_tool_loop_recoverable_schema_error_then_valid_call(self):
        from workbench.integration import tool_loop
        turns=[{'calls':[{'id':'bad','name':'lookup_order','input':{'order_id':42}}]},
               {'calls':[{'id':'fixed','name':'lookup_order','input':{'order_id':'M-1001'}}]},
               {'finish':True}]
        result=tool_loop(turns,'C-100')
        self.assertEqual('complete',result['status'])
        self.assertTrue(result['results'][0]['is_error'])
        self.assertFalse(result['results'][1]['is_error'])
        self.assertEqual(['bad','fixed'],[r['tool_use_id'] for r in result['results']])

    def test_capstone_heldout_asserts_every_named_case(self):
        from workbench.labs import capstone_acceptance
        result=capstone_acceptance()
        self.assertEqual(10,result['total'])
        self.assertEqual(result['total'],result['passed'])

    def test_cache_prefix_stops_at_first_changed_block(self):
        from workbench.engineering import cache_prefix_trace
        result=cache_prefix_trace([['sys','policy','A'],['sys','policy','B'],['sys','new-policy','B']])
        self.assertEqual([0,2,1],[r['identical_prefix_blocks'] for r in result])

    def test_pruning_rejects_duplicate_ids_instead_of_dropping_constraints(self):
        from workbench.engineering import prune_context
        rows=[{'id':'same','kind':'constraint','text':'keep'},{'id':'same','kind':'tool_noise','text':'noise'}]
        with self.assertRaises(Fault):
            prune_context(rows,100)

    def test_rpc_server_duplicate_request_and_unknown_method_are_errors(self):
        from workbench.mcp_server import Server
        server=Server()
        init={'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'test','version':'1'}}}
        self.assertIn('result',server.handle(init))
        self.assertIsNone(server.handle({'jsonrpc':'2.0','method':'notifications/initialized'}))
        self.assertEqual(-32600,server.handle(init)['error']['code'])
        self.assertEqual(-32601,server.handle({'jsonrpc':'2.0','id':2,'method':'system/exec'})['error']['code'])

if __name__=='__main__':
    unittest.main()
