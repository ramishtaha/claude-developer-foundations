"""A bounded schedule is an experiment, not real sleeps or network retries."""
def solve(case):
    delays=[]
    attempts=0
    schedule=case['statuses'][:case['cap']]
    for index,status in enumerate(schedule):
        attempts+=1
        if status==200:
            return {'attempts':attempts,'delays':delays,'status':'success'}
        if not case['safe'] or status not in {429,500,502,503,504,529,'timeout'}:
            return {'attempts':attempts,'delays':delays,'status':'fatal'}
        if index+1<len(schedule):
            delays.append(min(8,2**index))
    return {'attempts':attempts,'delays':delays,'status':'exhausted'}
