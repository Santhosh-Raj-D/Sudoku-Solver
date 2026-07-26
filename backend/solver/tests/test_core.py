import pytest
from solver.core import get_all_candidates, solve, find_empty
from solver.core import is_valid 
from solver.core import is_board_valid, get_candidates
from solver.core import generate_full_board, count_solutions
from solver.core import generate_puzzle, solve_with_steps

#test_solve_valid_puzzle — a real solvable puzzle,
#assert solve() returns True and board has no zeros left.

def test_solve_valid_puzzle():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0 ,0 ,7 ,9]
    ]
    assert solve(board) == True
    assert all(all(cell != 0 for cell in row) for row in board) 

#test_solve_unsolvable_puzzle — a puzzle with a conflict baked in
#(e.g. two 5s in the same row), assert solve() returns False.
def test_solve_unsolvable_puzzle():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 5, 0, 1, 9, 5, 0, 0, 0],  # Conflict: two '5's in the same row
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0 ,0 ,0 ,6],
        [0 ,6 ,0 ,0 ,0 ,0 ,2 ,8 ,0],
        [0 ,0 ,0 ,4 ,1 ,9 ,0 ,0 ,5],
        [0 ,0 ,0 ,0 ,8 ,0 ,7 ,9 ,4]
    ]
    assert solve(board) == False

#test_solve_already_solved_board 
#a fully solved valid board,assert solve() returns True 
#and board unchanged
def test_solve_already_solved_board():
    board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2 ,3],
        [4 ,2 ,6 ,8 ,5 ,3 ,7 ,9 ,1],
        [7 ,1 ,3 ,9 ,2 ,4 ,8 ,5 ,6],
        [9 ,6 ,1 ,5 ,3 ,7 ,2 ,8 ,4],
        [2 ,8 ,7 ,4 ,1 ,9 ,6 ,3 ,5],
        [3 ,4 ,5 ,2 ,8 ,6 ,1 ,7 ,9]
    ]
    original_board = [row[:] for row in board] # Deep copy
    assert solve(board) == True
    assert board == original_board

#test_find_empty_on_full_board 
#assert find_empty returns (None, None) on a full board.
def test_find_empty_on_full_board():
    board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8 ,5 ,9 ,7 ,6 ,1 ,4 ,2 ,3],
        [4 ,2 ,6 ,8 ,5 ,3 ,7 ,9 ,1],
        [7 ,1 ,3 ,9 ,2 ,4 ,8 ,5 ,6],
        [9 ,6 ,1 ,5 ,3 ,7 ,2 ,8 ,4],
        [2 ,8 ,7 ,4 ,1 ,9 ,6 ,3 ,5],
        [3 ,4 ,5 ,2 ,8 ,6 ,1 ,7 ,9]
    ]
    assert find_empty(board) == (None, None)

def test_is_board_valid_detects_conflict():
    board = [
        [5, 5, 0, 0, 7, 0, 0, 0, 0],  # conflict: two 5s in row 0
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    assert is_board_valid(board) == False

def test_is_board_valid_accepts_clean_board():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    assert is_board_valid(board) == True

def test_generate_full_board_is_valid_and_complete():
    board = generate_full_board()
    assert all(all(cell != 0 for cell in row) for row in board)
    assert is_board_valid(board)

def test_count_solutions_unique_puzzle():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    assert count_solutions(board) == 1

def test_count_solutions_full_board():
    board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]
    assert count_solutions(board) == 1

def test_generate_puzzle_has_unique_solution():
    puzzle = generate_puzzle('medium')
    test_copy = [row[:] for row in puzzle]
    assert count_solutions(test_copy) == 1

def test_generate_puzzle_easy_has_more_clues_than_hard():
    easy = generate_puzzle('easy')
    hard = generate_puzzle('hard')

    easy_clues = sum(1 for row in easy for cell in row if cell != 0)
    hard_clues = sum(1 for row in hard for cell in row if cell != 0)

    assert easy_clues > hard_clues

def test_generate_puzzle_invalid_difficulty_raises():
    with pytest.raises(ValueError):
        generate_puzzle('impossible')

def test_solve_with_steps_returns_solved_and_steps():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    solved, steps = solve_with_steps(board)
    assert solved == True
    assert len(steps) > 0
    assert all('row' in s and 'col' in s and 'value' in s and 'action' in s for s in steps)

def test_get_candidates_for_empty_cell():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    candidates = get_candidates(board, 0, 2)
    assert isinstance(candidates, list)
    assert all(1 <= c <= 9 for c in candidates)

def test_get_candidates_for_filled_cell_is_empty():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    assert get_candidates(board, 0, 0) == []

def test_get_all_candidates_shape():
    board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    all_candidates = get_all_candidates(board)
    assert len(all_candidates) == 9
    assert all(len(row) == 9 for row in all_candidates)
    assert all_candidates[0][0] == []  # filled cell
    assert len(all_candidates[0][2]) > 0  # empty cell has candidates
    