def solve(case):
    """TODO: classify fatal errors and unsafe replay before retrying."""
    delays=[]
    attempts=0
    for status in case['statuses'][:case['cap']]:
        attempts+=1
        if status==200:
            return {'attempts':attempts,'delays':delays,'status':'success'}
        if attempts<min(case['cap'],len(case['statuses'])):
            delays.append(2**(attempts-1))
    return {'attempts':attempts,'delays':delays,'status':'exhausted'}
