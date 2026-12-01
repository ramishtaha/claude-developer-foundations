"""WB-01: exact independent-audit repros plus neighboring malformed states."""
import copy
import unittest
from workbench.core import Fault
from workbench.integration import parse_stream
from workbench.tests.test_integration import complete_events, sse_bytes


def block_stream(block, reason='end_turn'):
    return [{'type':'message_start'},
            {'type':'content_block_start','index':0,'content_block':block},
            {'type':'content_block_stop','index':0},
            {'type':'message_delta','delta':{'stop_reason':reason}},
            {'type':'message_stop'}]


class AuditStreamTests(unittest.TestCase):
    def reject(self, events):
        with self.assertRaises(Fault):
            parse_stream([sse_bytes(events)])

    def test_audit_tool_input_array_without_fragments_is_rejected(self):
        self.reject(block_stream({'type':'tool_use','id':'x','name':'lookup_order','input':['not-an-object']},'tool_use'))

    def test_audit_numeric_text_start_without_deltas_is_rejected(self):
        self.reject(block_stream({'type':'text','text':7}))

    def test_audit_boolean_stop_index_cannot_close_block_zero(self):
        events=block_stream({'type':'text','text':''})
        events[2]['index']=False
        self.reject(events)

    def test_audit_truncation_cannot_be_overwritten_by_end_turn(self):
        self.reject([{'type':'message_start'},
                     {'type':'message_delta','delta':{'stop_reason':'max_tokens'}},
                     {'type':'message_delta','delta':{'stop_reason':'end_turn'}},
                     {'type':'message_stop'}])

    def test_audit_null_error_raises_controlled_fault(self):
        self.reject([{'type':'error','error':None}])

    def test_all_indexed_events_require_exact_nonnegative_integer(self):
        for kind in ('content_block_delta','content_block_stop'):
            for index in (False,True,-1,0.0,[],None,'0'):
                with self.subTest(kind=kind,index=index):
                    events=complete_events()
                    target=next(e for e in events if e['type']==kind)
                    target['index']=index
                    self.reject(events)

    def test_supported_start_blocks_require_fields_and_unique_tool_ids(self):
        for block in ({'type':'text'}, {'type':'tool_use','name':'lookup_order','input':{}},
                      {'type':'tool_use','id':'x','name':None,'input':{}},
                      {'type':'tool_use','id':'x','name':'lookup_order'},
                      {'type':[]}, {'type':'tool_use','id':[],'name':'lookup_order','input':{}}):
            with self.subTest(block=block):
                self.reject(block_stream(block,'tool_use'))
        events=complete_events()
        extra=[{'type':'content_block_start','index':2,'content_block':{'type':'tool_use','id':'u1','name':'lookup_order','input':{}}},
               {'type':'content_block_stop','index':2}]
        self.reject(events[:-3]+extra+events[-3:])

    def test_malformed_delta_usage_and_error_containers_are_controlled_faults(self):
        for value in (None,[],7,'bad'):
            for kind,key in (('content_block_delta','delta'),('message_delta','delta'),('message_delta','usage'),('error','error')):
                with self.subTest(kind=kind,key=key,value=value):
                    events=complete_events()
                    if kind=='error':
                        events=[{'type':'error','error':value}]
                    else:
                        next(e for e in events if e['type']==kind)[key]=value
                    self.reject(events)

    def test_terminal_reason_is_immutable_and_forbids_later_content(self):
        for first,last in (('refusal','end_turn'),('end_turn','tool_use'),('tool_use','end_turn')):
            with self.subTest(first=first,last=last):
                self.reject([{'type':'message_start'},
                             {'type':'message_delta','delta':{'stop_reason':first}},
                             {'type':'message_delta','delta':{'stop_reason':last}},
                             {'type':'message_stop'}])
        self.reject([{'type':'message_start'},
                     {'type':'message_delta','delta':{'stop_reason':'end_turn'}},
                     *block_stream({'type':'text','text':'late'})[1:]])

    def test_good_multiple_blocks_fragmented_utf8_and_cumulative_usage_remain(self):
        wire=sse_bytes(complete_events())
        result=parse_stream([wire[i:i+1] for i in range(len(wire))])
        self.assertEqual('café',result['blocks'][0]['text'])
        self.assertEqual({'order_id':'M-1001'},result['blocks'][1]['input'])
        self.assertEqual(9,result['output_tokens'])
        self.assertTrue(result['complete'])
        self.assertEqual({},parse_stream([sse_bytes(block_stream({'type':'tool_use','id':'empty','name':'lookup_order','input':{}},'tool_use'))])['blocks'][0]['input'])

if __name__=='__main__':
    unittest.main()
