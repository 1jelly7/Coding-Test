def solution(n):    
    matrix = [[0] * n for _ in range(n)]
    
    for i in range(n):
        matrix[i][i] = 1
    
    return matrix