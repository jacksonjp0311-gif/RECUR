"""Exact certificates for nonnegative square-root intervals."""
from math_reference import rational
from math_library import receipt
import time

def sqrt_bound(x,lo,hi):
    t=time.perf_counter_ns();x,lo,hi=map(rational,(x,lo,hi))
    valid=0<=lo<=hi and lo*lo<=x<=hi*hi
    return receipt(operation='sqrt_interval',status='pass' if valid else 'fail',x=str(x),lower=str(lo),upper=str(hi),width=str(hi-lo) if valid else None,elapsed_ns=time.perf_counter_ns()-t)
