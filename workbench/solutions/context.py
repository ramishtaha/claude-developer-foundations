"""Budget mandatory facts first. Noise removal is not model summarization."""
def solve(case):
    required=[r for r in case['rows'] if r['kind'] in {'constraint','evidence','task'}]
    if sum(len(r['text']) for r in required)>case['cap']:
        return 'overflow'
    return [r['id'] for r in required]
