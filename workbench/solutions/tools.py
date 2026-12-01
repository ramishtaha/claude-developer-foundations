"""Reject, don't normalize, source identifiers or accept caller identity fields."""
import re


def solve(arguments):
    return (type(arguments) is dict and set(arguments)=={'order_id'}
            and type(arguments['order_id']) is str
            and re.fullmatch(r'M-[0-9]{4}',arguments['order_id']) is not None)
