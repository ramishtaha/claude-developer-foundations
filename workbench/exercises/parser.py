import json


def solve(case):
    """TODO: validate completion, exact fields, types, enum and duplicate keys."""
    try:
        return type(json.loads(case['raw'])) is dict
    except ValueError:
        return False
