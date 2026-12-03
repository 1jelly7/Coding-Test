def solution(n):    
    return [[1 if row == col else 0 for col in range(n)] for row in range(n)]