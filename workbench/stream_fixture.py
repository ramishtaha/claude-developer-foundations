"""Original synthetic protocol events; not a captured or invented model answer."""
import json


def stream_fixture(complete=True):
    events=[{'type':'message_start','message':{'id':'offline-event-fixture'}},
            {'type':'content_block_start','index':0,'content_block':{'type':'text','text':''}},
            {'type':'content_block_delta','index':0,'delta':{'type':'text_delta','text':'Return café lamp: '}},
            {'type':'content_block_stop','index':0},
            {'type':'content_block_start','index':1,'content_block':{'type':'tool_use','id':'fixture-call-1','name':'lookup_order','input':{}}},
            {'type':'content_block_delta','index':1,'delta':{'type':'input_json_delta','partial_json':'{"order_id":'}},
            {'type':'content_block_delta','index':1,'delta':{'type':'input_json_delta','partial_json':'"M-1001"}'}},
            {'type':'content_block_stop','index':1},
            {'type':'message_delta','delta':{'stop_reason':'tool_use'},'usage':{'output_tokens':8}},
            {'type':'message_delta','delta':{},'usage':{'output_tokens':11}},
            {'type':'message_stop'}]
    if not complete:
        events=events[:-1]
    raw=': synthetic fixture\r\n\r\n'+''.join('event: '+e['type']+'\r\ndata: '+json.dumps(e,ensure_ascii=False)+'\r\n\r\n' for e in events)
    wire=raw.encode('utf-8')
    # byte-sized fragmentation splits multibyte UTF-8 and JSON fields on purpose.
    return [wire[i:i+1] for i in range(len(wire))]
