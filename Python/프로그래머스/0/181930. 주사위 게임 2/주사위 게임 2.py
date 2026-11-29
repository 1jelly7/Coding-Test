from math import prod

MAX_POWER_BY_DISTINCT = {3: 1, 2: 2, 1: 3}

def _power_sum(dice, exponent):
    return sum(die**exponent for die in dice)

def solution(a, b, c):
    dice = (a, b, c)
    
    distinct_count = len(set(dice))
    highest_power = MAX_POWER_BY_DISTINCT[distinct_count]
    
    return prod(_power_sum(dice, k) for k in range(1, highest_power + 1))