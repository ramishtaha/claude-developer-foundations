def solve(case):
    """TODO: correlate pending IDs, reject reuse, bound every event."""
    for event in case['events'][:case['cap']]:
        if event['type']=='finish':
            return 'complete'
    return 'budget_exhausted'
