import json


def solve(case):
    """TODO: block_stop is not message_stop. Preserve all blocks and UTF-8."""
    text=''
    wire=b''.join(case['chunks']).decode('utf-8',errors='replace')
    for line in wire.splitlines():
        if not line.startswith('data: '):
            continue
        event=json.loads(line[6:])
        if event['type']=='content_block_delta':
            text+=event['delta'].get('text','')
        if event['type']=='content_block_stop':
            return {'text':text,'complete':True}
    return {'text':text,'complete':False}
