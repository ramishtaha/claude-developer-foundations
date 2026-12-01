"""Fictional USD/million: input 2, write 2.5, read 0.2, output 10.
input excludes cache writes/reads. Decimal avoids binary monetary rounding.
"""
from decimal import Decimal


def solve(usage):
    prices={'input':'2','cache_write':'2.5','cache_read':'0.2','output':'10'}
    total=sum((Decimal(usage[k])*Decimal(rate) for k,rate in prices.items()),Decimal(0))/Decimal(1_000_000)
    return format(total,'.6f')
