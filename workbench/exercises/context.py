def solve(case):
    """TODO: retain mandatory old constraints/evidence before newest-turn noise."""
    used=0
    kept=[]
    for row in reversed(case['rows']):
        if used+len(row['text'])<=case['cap']:
            kept.append(row['id'])
            used+=len(row['text'])
    return [row['id'] for row in case['rows'] if row['id'] in kept]
