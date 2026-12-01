def solve(case):
    """TODO: disagreement has a direction: false positive differs from negative."""
    result={'tp':0,'tn':0,'fp':0,'fn':0}
    for human,judge in zip(case['human'],case['judge']):
        if human==judge:
            result['tp' if human else 'tn']+=1
        else:
            result['fn']+=1
    return result
