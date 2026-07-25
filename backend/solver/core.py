
# Check if placing num at board[row][col] violates row, column, or 3x3 box constraints
def is_valid(board, row, col, num):

    return not (num in board[row] or
                num in [board[i][col] for i in range(9)] or
                num in [board[i][j] for i in range(row - row % 3, row - row % 3 + 3) for j in range(col - col % 3, col - col % 3 + 3)])

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None, None

# Recursive backtracking solver: fills empty cells with 1-9, backtracks on failure
# Returns True if solved, mutates board in place
def solve(board):
    row, col = find_empty(board)
    if row is None:  # No empty cell found, puzzle solved
        return True

    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num  # Place num

            if solve(board):  # Recur
                return True

            board[row][col] = 0  # Backtrack

    return False  # Trigger backtracking

# Check if the entire board (as given, pre-solve) has no 
# row/col/box conflicts
# Ignores empty cells (0), only checks placed digits for duplicates
def is_board_valid(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                num = board[i][j]
                board[i][j] = 0  # Temporarily set to 0 for validation
                if not is_valid(board, i, j, num):
                    board[i][j] = num  # Restore the number
                    return False
                board[i][j] = num  # Restore the number
    return True