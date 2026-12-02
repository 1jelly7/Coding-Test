from math import isqrt

def solution(limit):
    is_composite = bytearray(limit + 1)
    for number in range(2, isqrt(limit) + 1):
        if is_composite[number]:
            continue
        
        for multiple in range(number * number, limit + 1, number):
            is_composite[multiple] = 1
    
    return sum(is_composite)