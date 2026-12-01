"""Approval AND explicit scope AND implemented action. No effect is executed."""
def solve(case):
    return (case['action']=='draft' and case['approved'] is True
            and type(case['scopes']) is list and 'draft:write' in case['scopes'])
