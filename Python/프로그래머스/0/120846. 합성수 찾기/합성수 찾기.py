def solution(n):
    composite_count = 0
    
    for value in range(1, n + 1):
        temp = value
        divisor_count = 1
        
        while temp > 1:
            for divisor in range(2, temp + 1):
                if temp % divisor == 0:
                    temp //= divisor
                    divisor_count += 1
                    break
        
        if divisor_count >= 3:
            composite_count += 1
    
    return composite_count