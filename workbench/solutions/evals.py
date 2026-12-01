"""Truth is the human reference, prediction is the candidate judge label."""
def solve(case):
    result={'tp':0,'tn':0,'fp':0,'fn':0}
    for human,judge in zip(case['human'],case['judge']):
        if judge:
            result['tp' if human else 'fp']+=1
        else:
            result['fn' if human else 'tn']+=1
    return result
