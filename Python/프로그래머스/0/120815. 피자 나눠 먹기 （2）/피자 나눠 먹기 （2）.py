from math import gcd

SLICE_PER_PIZZA = 6

def solution(n):
    return n // gcd(6, n)