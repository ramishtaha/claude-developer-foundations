"""SSE exercise: buffer UTF-8 bytes, frame events, keep all indexed text blocks.
Production integration.parse_stream additionally validates tool blocks and usage.
"""
import json


def solve(case):
    text_by_index={}
    active=set()
    started=False
    complete=False
    def result(done=False):
        return {'text':''.join(text_by_index[i] for i in sorted(text_by_index)), 'complete':done}
    try:
        wire=b''.join(case['chunks']).decode('utf-8').replace('\r\n','\n')
        frames=wire.split('\n\n')
        if frames[-1]:
            return result()
        for frame in frames[:-1]:
            fields=[line[5:].lstrip(' ') for line in frame.split('\n') if line.startswith('data:')]
            if not fields:
                continue
            event=json.loads('\n'.join(fields))
            kind=event['type']
            if complete or kind=='error':
                return result()
            if kind=='message_start':
                if started:
                    return result()
                started=True
            elif not started:
                return result()
            elif kind=='content_block_start':
                index=event['index']
                if index in text_by_index:
                    return result()
                text_by_index[index]=event['content_block'].get('text','')
                active.add(index)
            elif kind=='content_block_delta':
                index=event['index']
                if index not in active:
                    return result()
                text_by_index[index]+=event['delta'].get('text','')
            elif kind=='content_block_stop':
                if event['index'] not in active:
                    return result()
                active.remove(event['index'])
            elif kind=='message_stop':
                if active:
                    return result()
                complete=True
        return result(complete)
    except (ValueError,UnicodeError,KeyError,TypeError):
        return result()
