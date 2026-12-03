def solution(board, k):
    total = 0
    
    for row_index, row in enumerate(board):
        last_col = k - row_index
        if last_col < 0:
            break
        
        total += sum(row[: last_col + 1])
    
    return total