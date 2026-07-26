import { useState } from 'react';
import './SudokuBoard.css';

export default function SudokuBoard() {
    const [board, setBoard] = useState<number[][]>(
        Array(9)
            .fill(null)
            .map(() => Array(9).fill(0))
    );

    const [originalBoard, setOriginalBoard] = useState<number[][]>(
        Array(9)
            .fill(null)
            .map(() => Array(9).fill(0))
    );

    const [error, setError] = useState<string | null>(null);

    const [difficulty, setDifficulty] = useState<
        'easy' | 'medium' | 'hard'
    >('medium');

    // Controls whether candidates are displayed
    const [showCandidates, setShowCandidates] = useState(false);

    // Stores candidate digits for every cell
    const [candidates, setCandidates] = useState<number[][][]>(
        Array(9)
            .fill(null)
            .map(() =>
                Array(9)
                    .fill(null)
                    .map(() => [])
            )
    );

    // Handle changes to individual Sudoku cells
    const handleChange = (
        row: number,
        col: number,
        value: string
    ) => {
        const num = value === '' ? 0 : parseInt(value, 10);

        if (isNaN(num) || num < 0 || num > 9) {
            return;
        }

        const newBoard = board.map((r) => [...r]);
        newBoard[row][col] = num;

        setBoard(newBoard);

        // Hide candidates because the board has changed
        setShowCandidates(false);
    };

    // Solve the current Sudoku puzzle
    const handleSolve = async () => {
        setError(null);
        setShowCandidates(false);

        // Save the current puzzle before solving
        setOriginalBoard(
            board.map((row) => [...row])
        );

        try {
            const response = await fetch(
                'http://127.0.0.1:8000/api/solve/',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ board }),
                }
            );

            const data = await response.json();

            if (!response.ok) {
                setError(
                    data.error || 'Something went wrong.'
                );
                return;
            }

            setBoard(data.solution);
        } catch (err) {
            setError('Failed to reach the server.');
        }
    };

    // Reset board to the original puzzle
    const handleReset = () => {
        setBoard(
            originalBoard.map((row) => [...row])
        );

        setShowCandidates(false);
        setError(null);
    };

    // Clear the board completely
    const handleClear = () => {
        const emptyBoard = Array(9)
            .fill(null)
            .map(() => Array(9).fill(0));

        setBoard(emptyBoard);
        setOriginalBoard(emptyBoard);
        setCandidates(
            Array(9)
                .fill(null)
                .map(() =>
                    Array(9)
                        .fill(null)
                        .map(() => [])
                )
        );
        setShowCandidates(false);
        setError(null);
    };

    // Generate a new Sudoku puzzle
    const handleGenerate = async () => {
        setError(null);
        setShowCandidates(false);

        try {
            const response = await fetch(
                `http://127.0.0.1:8000/api/generate/?difficulty=${difficulty}`,
                {
                    method: 'GET',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                }
            );

            const data = await response.json();

            if (!response.ok) {
                setError(
                    data.error || 'Something went wrong.'
                );
                return;
            }

            // Load the generated puzzle
            setBoard(data.puzzle);

            // Save a copy for the Reset button
            setOriginalBoard(
                data.puzzle.map(
                    (row: number[]) => [...row]
                )
            );
        } catch (err) {
            setError('Failed to reach the server.');
        }
    };

    // Fetch solve steps and animate them onto the board
    const handleSolveVisualize = async () => {
        setError(null);
        setShowCandidates(false);

        // Save the current puzzle before solving
        setOriginalBoard(
            board.map((row) => [...row])
        );

        try {
            const response = await fetch(
                'http://127.0.0.1:8000/api/solve-steps/',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ board }),
                }
            );

            const data = await response.json();

            if (!response.ok) {
                setError(
                    data.error || 'Something went wrong.'
                );
                return;
            }

            const steps = data.steps;
            let index = 0;

            // Work on a local copy to avoid stale React state
            const workingBoard = board.map(
                (row) => [...row]
            );

            const interval = setInterval(() => {
                if (index >= steps.length) {
                    clearInterval(interval);
                    return;
                }

                const step = steps[index];

                const displayValue =
                    step.action === 'place'
                        ? step.value
                        : 0;

                workingBoard[step.row][step.col] =
                    displayValue;

                // Push a fresh copy to React state
                setBoard(
                    workingBoard.map(
                        (row) => [...row]
                    )
                );

                index++;
            }, 30);
        } catch (err) {
            setError(
                'Failed to reach the server.'
            );
        }
    };

    // Toggle and fetch candidate digits for all empty cells
    const handleToggleCandidates = async () => {
        // If candidates are already visible, hide them
        if (showCandidates) {
            setShowCandidates(false);
            return;
        }

        setError(null);

        try {
            const response = await fetch(
                'http://127.0.0.1:8000/api/candidates/',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ board }),
                }
            );

            const data = await response.json();

            if (!response.ok) {
                setError(
                    data.error || 'Something went wrong.'
                );
                return;
            }

            // Store candidate data from backend
            setCandidates(data.candidates);

            // Show candidate grids
            setShowCandidates(true);
        } catch (err) {
            setError(
                'Failed to reach the server.'
            );
        }
    };

    return (
        <div>
            <div className="sudoku-board">
                {board.map((row, rowIndex) =>
                    row.map((cell, colIndex) => (
                        <div
                            key={`${rowIndex}-${colIndex}`}
                            className={`
                                cell-wrapper
                                ${
                                    colIndex % 3 === 0
                                        ? 'border-left-thick'
                                        : ''
                                }
                                ${
                                    rowIndex % 3 === 0
                                        ? 'border-top-thick'
                                        : ''
                                }
                            `}
                        >
                            {showCandidates &&
                            cell === 0 ? (
                                <div className="candidates-grid">
                                    {Array.from(
                                        {
                                            length: 9,
                                        },
                                        (_, i) => i + 1
                                    ).map((num) => (
                                        <span
                                            key={num}
                                            className="candidate-digit"
                                        >
                                            {candidates[
                                                rowIndex
                                            ][
                                                colIndex
                                            ].includes(
                                                num
                                            )
                                                ? num
                                                : ''}
                                        </span>
                                    ))}
                                </div>
                            ) : (
                                <input
                                    type="text"
                                    maxLength={1}
                                    value={
                                        cell === 0
                                            ? ''
                                            : cell
                                    }
                                    onChange={(e) =>
                                        handleChange(
                                            rowIndex,
                                            colIndex,
                                            e.target.value
                                        )
                                    }
                                    className="cell"
                                />
                            )}
                        </div>
                    ))
                )}
            </div>

            <div className="controls">
                <select
                    value={difficulty}
                    onChange={(e) =>
                        setDifficulty(
                            e.target.value as
                                | 'easy'
                                | 'medium'
                                | 'hard'
                        )
                    }
                >
                    <option value="easy">
                        Easy
                    </option>

                    <option value="medium">
                        Medium
                    </option>

                    <option value="hard">
                        Hard
                    </option>
                </select>

                <button onClick={handleGenerate}>
                    New Puzzle
                </button>

                <button onClick={handleSolve}>
                    Solve
                </button>

                <button onClick={handleSolveVisualize}>
                    Solve (Visualize)
                </button>

                <button onClick={handleToggleCandidates}>
                    {showCandidates
                        ? 'Hide Candidates'
                        : 'Show Candidates'}
                </button>

                <button onClick={handleReset}>
                    Reset
                </button>

                <button onClick={handleClear}>
                    Clear
                </button>
            </div>

            {error && (
                <p className="error-message">
                    {error}
                </p>
            )}
        </div>
    );
}