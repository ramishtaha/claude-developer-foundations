"""Check stop reason before parsing, then fail closed on duplicate/type drift."""
import json


def solve(case):
    if case['stop']!='end_turn':
        return False
    def unique(items):
        obj={}
        for key,value in items:
            if key in obj:
                raise ValueError('duplicate')
            obj[key]=value
        return obj
    try:
        obj=json.loads(case['raw'],object_pairs_hook=unique)
        return (type(obj) is dict and set(obj)=={'ticket_id','decision','source_ids'}
                and type(obj['ticket_id']) is str and bool(obj['ticket_id'].strip())
                and type(obj['decision']) is str and obj['decision'] in {'review','deny','not_found'}
                and type(obj['source_ids']) is list
                and all(type(s) is str and bool(s) for s in obj['source_ids'])
                and len(set(obj['source_ids']))==len(obj['source_ids'])
                and (obj['decision']!='not_found' or not obj['source_ids']))
    except (ValueError,TypeError):
        return False
