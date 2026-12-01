"""Every event consumes budget; results resolve exactly one prior call."""
def solve(case):
    pending=set()
    seen=set()
    for index,event in enumerate(case['events']):
        if index>=case['cap']:
            return 'budget_exhausted'
        kind=event['type']
        if kind=='call':
            identifier=event['id']
            if identifier in seen:
                return 'duplicate_id'
            seen.add(identifier)
            pending.add(identifier)
        elif kind=='result':
            identifier=event['id']
            if identifier not in pending:
                return 'correlation_error'
            pending.remove(identifier)
        elif kind=='finish':
            return 'correlation_error' if pending else 'complete'
    return 'incomplete'
