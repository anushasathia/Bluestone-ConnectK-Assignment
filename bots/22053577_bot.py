import random

my_id = None
connect_k = None

def init(isFirst, connectK):
    global my_id, connect_k
    my_id = 1 if isFirst else 2
    connect_k = connectK

def next_move(board):
    valid_cols = [c for c in range(len(board[0])) if board[0][c] == 0]
    # Try winning move
    for c in valid_cols:
        if check_move_wins(board, c, my_id):
            return c
    # Try block opponent's winning move
    opponent = 1 if my_id == 2 else 2
    for c in valid_cols:
        if check_move_wins(board, c, opponent):
            return c
    # Random fallback
    return random.choice(valid_cols)

def check_move_wins(board, col, player):
    for r in range(len(board)-1, -1, -1):
        if board[r][col] == 0:
            temp = [row[:] for row in board]
            temp[r][col] = player
            return has_won(temp, r, col, player)
    return False

def has_won(board, row, col, player):
    directions = [(1,0), (0,1), (1,1), (1,-1)]
    for dr, dc in directions:
        count = 1
        for d in [1,-1]:
            nr, nc = row, col
            while True:
                nr += dr*d
                nc += dc*d
                if 0 <= nr < len(board) and 0 <= nc < len(board[0]) and board[nr][nc] == player:
                    count += 1
                else:
                    break
        if count >= connect_k:
            return True
    return False
