def solution(board, k):
    return sum(sum(board[i][j] if i + j <= k else 0 for j in range(len(board[0]))) for i in range(len(board)))