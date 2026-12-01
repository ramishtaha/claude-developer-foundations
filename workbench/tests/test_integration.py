"""Boundary tests use adversarial inputs not copied from lab scenarios."""
import json
import unittest
from workbench.core import Fault


def sse_bytes(events):
    return ''.join('event: '+e['type']+'\r\ndata: '+json.dumps(e,ensure_ascii=False)+'\r\n\r\n' for e in events).encode('utf-8')


def complete_events():
    return [
        {'type':'message_start','message':{'id':'fixture-only'}},
        {'type':'content_block_start','index':0,'content_block':{'type':'text','text':''}},
        {'type':'content_block_delta','index':0,'delta':{'type':'text_delta','text':'café'}},
        {'type':'content_block_stop','index':0},
        {'type':'content_block_start','index':1,'content_block':{'type':'tool_use','id':'u1','name':'lookup_order','input':{}}},
        {'type':'content_block_delta','index':1,'delta':{'type':'input_json_delta','partial_json':'{"order_id":'}},
        {'type':'content_block_delta','index':1,'delta':{'type':'input_json_delta','partial_json':'"M-1001"}'}},
        {'type':'content_block_stop','index':1},
        {'type':'message_delta','delta':{'stop_reason':'tool_use'},'usage':{'output_tokens':7}},
        {'type':'message_delta','delta':{},'usage':{'output_tokens':9}},
        {'type':'message_stop'}]


class IntegrationTests(unittest.TestCase):
    def test_parser_rejects_duplicate_boolean_unknown_fields_and_stops(self):
        from workbench.integration import parse_triage
        good = '{"ticket_id":"T-008","decision":"review","source_ids":["MER-RET-01"]}'
        self.assertEqual('review', parse_triage(good)['decision'])
        bad = [good[:-1], good.replace('"review"','true'),good.replace('"source_ids"','"extra"'),
               good.replace('"decision":"review"','"decision":"review","decision":"deny"'),
               good.replace('["MER-RET-01"]','[7]')]
        for raw in bad:
            with self.subTest(raw=raw), self.assertRaises(Fault):
                parse_triage(raw)
        for reason in ('max_tokens','refusal','tool_use'):
            with self.subTest(reason=reason), self.assertRaises(Fault):
                parse_triage(good,reason)

    def test_stream_one_byte_chunks_reconstructs_text_and_tool_and_cumulative_usage(self):
        from workbench.integration import parse_stream
        raw = sse_bytes(complete_events())
        result = parse_stream([raw[i:i+1] for i in range(len(raw))])
        self.assertEqual('café', result['blocks'][0]['text'])
        self.assertEqual({'order_id':'M-1001'},result['blocks'][1]['input'])
        self.assertEqual(9,result['output_tokens'])
        self.assertEqual('tool_use',result['stop_reason'])

    def test_stream_missing_stop_error_and_out_of_order_are_not_success(self):
        from workbench.integration import parse_stream
        for events in (complete_events()[:-1], [{'type':'error','error':{'type':'overloaded_error'}}],
                       [complete_events()[2]],complete_events()[:3]+[{'type':'message_stop'}]):
            with self.subTest(events=events), self.assertRaises(Fault):
                parse_stream([sse_bytes(events)])

    def test_retry_never_replays_unsafe_or_auth_and_caps_delay(self):
        from workbench.integration import retry_plan
        self.assertEqual([1,2],retry_plan([429,503,200],3)['delays'])
        self.assertEqual('fatal',retry_plan([401,200],3)['status'])
        self.assertEqual(1,retry_plan([503,200],3,idempotent=False)['attempts'])
        self.assertEqual('exhausted',retry_plan([503]*8,3)['status'])
        self.assertEqual([8],retry_plan([429,200],3,retry_after=900)['delays'])

    def test_message_history_correlates_every_pending_id(self):
        from workbench.integration import validate_messages
        history=[{'role':'user','content':'lookup'}, {'role':'assistant','content':[
            {'type':'tool_use','id':'one','name':'lookup_order','input':{'order_id':'M-1001'}}]},
            {'role':'user','content':[{'type':'tool_result','tool_use_id':'one','content':'found'}]}]
        self.assertEqual(3,validate_messages(history)['turns'])
        history[-1]['content'][0]['tool_use_id']='wrong'
        with self.assertRaises(Fault):
            validate_messages(history)

    def test_bounded_loop_detects_nonprogress_and_budget_and_preserves_ids(self):
        from workbench.integration import tool_loop
        call={'id':'x','name':'lookup_order','input':{'order_id':'M-1001'}}
        result=tool_loop([{'calls':[call]}, {'finish':True}], 'C-100', 3)
        self.assertEqual('complete',result['status'])
        self.assertEqual('x',result['results'][0]['tool_use_id'])
        repeated=dict(call,id='y')
        self.assertEqual('nonprogress',tool_loop([{'calls':[call]},{'calls':[repeated]}],'C-100',3)['status'])
        self.assertEqual('budget_exhausted',tool_loop([{'calls':[call]},{'finish':True}],'C-100',1)['status'])

    def test_ingestion_checks_tenant_session_expiration_size_and_type(self):
        from workbench.integration import ingest
        good={'mime':'application/pdf','size':24,'tenant':'meridian','session':'s1','expires_at':500}
        self.assertEqual('document',ingest(good,'meridian','s1',100)['type'])
        for key,value in [('mime','application/x-executable'),('size',99999999),('tenant','other'),('session','s2'),('expires_at',100)]:
            with self.subTest(key=key), self.assertRaises(Fault):
                ingest(dict(good,**{key:value}),'meridian','s1',100)

if __name__ == '__main__':
    unittest.main()
