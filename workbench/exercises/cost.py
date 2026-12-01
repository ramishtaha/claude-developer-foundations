from decimal import Decimal


def solve(usage):
    """TODO: cache writes and reads are separate, disjoint priced categories."""
    total=(Decimal(usage['input'])*2+Decimal(usage['output'])*10)/1_000_000
    return format(total,'.6f')
