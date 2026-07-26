import random

# Generate a complete, randomly-filled, valid 9x9 Sudoku solution
# Same as backtracking solve, but tries digits in random order for variety
def generate_full_board():
    board = [[0 for _ in range(9)] for _ in range(9)]
    def fill_board():
        row, col = find_empty(board)
        if row is None:
            return True

        nums = list(range(1, 10))
        random.shuffle(nums)  # Randomize the order of numbers to try

        for num in nums:
            if is_valid(board, row, col, num):
                board[row][col] = num
                if fill_board():
                    return True
                board[row][col] = 0  # Backtrack

        return False

    fill_board()
    return board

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

# Count how many solutions a board has, stopping early once `limit` is reached
# Used to verify puzzle uniqueness — we only care if count is 0, 1, or "more than 1"
def count_solutions(board, limit=2):
    row, col = find_empty(board)
    if row is None:
        return 1  # Found a valid solution

    count = 0
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            count += count_solutions(board, limit)
            board[row][col] = 0  # Backtrack

            if count >= limit:
                break  # Stop counting if we reach the limit

    return count

# Generate a Sudoku puzzle with a unique solution at the given difficulty
# difficulty: 'easy', 'medium', or 'hard' — controls how many clues remain
def generate_puzzle(difficulty='medium'):
    full_board = generate_full_board()
    puzzle = [row[:] for row in full_board]

    difficulty_map = {'easy': 40, 'medium': 50, 'hard': 60}
    if difficulty not in difficulty_map:
        raise ValueError("Difficulty must be 'easy', 'medium', or 'hard'.")
    cells_to_remove = difficulty_map[difficulty]

    positions = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(positions)

    removed = 0
    for row, col in positions:
        if removed >= cells_to_remove:
            break

        removed_value = puzzle[row][col]
        puzzle[row][col] = 0

        test_copy = [r[:] for r in puzzle]  # test on a copy, not the real puzzle
        if count_solutions(test_copy) != 1:
            puzzle[row][col] = removed_value  # restore, uniqueness broken
        else:
            removed += 1

    return puzzle

# Backtracking solve that records every placement and backtrack as a step
# Returns (solved: bool, steps: list of dicts with row, col, value, action)
def solve_with_steps(board):
    steps = []

    def backtrack():
        row, col = find_empty(board)
        if row is None:
            return True  # Solved

        for num in range(1, 10):
            if is_valid(board, row, col, num):
                board[row][col] = num
                steps.append({'row': row, 'col': col, 'value': num, 'action': 'place'})

                if backtrack():
                    return True

                board[row][col] = 0  # Backtrack
                steps.append({'row': row, 'col': col, 'value': num, 'action': 'remove'})

        return False

    solved = backtrack()
    return solved, steps

# Return list of valid candidate digits (1-9) for an empty cell at (row, col)
# Reuses is_valid to check each digit against row/col/box constraints
def get_candidates(board, row, col):
    if board[row][col] != 0:
        return []  # Not an empty cell

    candidates = []
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            candidates.append(num)

    return candidates

# Return a 9x9 structure where each cell is either the list of valid
# candidates (if empty) or an empty list (if already filled)
def get_all_candidates(board):
    all_candidates = []
    for r in range(9):
        row_candidates = []
        for c in range(9):
            if board[r][c] == 0:
                row_candidates.append(get_candidates(board, r, c))
            else:
                row_candidates.append([])  # Already filled
        all_candidates.append(row_candidates)
    return all_candidates
