import { useState } from 'react';
import './SudokuBoard.css';

export default function SudokuBoard() {
    const [board, setBoard] = useState<number[][]>(Array(9).fill(null).map(() => Array(9).fill(0)));
    const [originalBoard, setOriginalBoard] = useState<number[][]>(Array(9).fill(null).map(() => Array(9).fill(0)));
    const [error, setError] = useState<string | null>(null);

    const handleChange = (row: number, col: number, value: string) => {
        const num = value === '' ? 0 : parseInt(value, 10);
        if (isNaN(num) || num < 0 || num > 9) return;

        const newBoard = board.map(r => [...r]);
        newBoard[row][col] = num;
        setBoard(newBoard);
    };

    const handleSolve = async () => {
        setError(null);
        setOriginalBoard(board.map(r => [...r])); // snapshot BEFORE solving

        try {
            const response = await fetch('http://127.0.0.1:8000/api/solve/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ board })
            });

            const data = await response.json();

            if (!response.ok) {
                setError(data.error || 'Something went wrong.');
                return;
            }

            setBoard(data.solution);
        } catch (err) {
            setError('Failed to reach the server.');
        }
    };

    // Reset board to the original puzzle input (before solving)
    const handleReset = () => {
        setBoard(originalBoard.map(r => [...r]));
        setError(null);
    };

    // Clear board completely to an empty 9x9 grid
    const handleClear = () => {
        const empty = Array(9).fill(null).map(() => Array(9).fill(0));
        setBoard(empty);
        setOriginalBoard(empty);
        setError(null);
    };

    return (
        <div>
            <div className="sudoku-board">
                {board.map((row, rowIndex) => (
                    row.map((cell, colIndex) => (
                        <input
                            key={`${rowIndex}-${colIndex}`}
                            type="text"
                            maxLength={1}
                            value={cell === 0 ? '' : cell}
                            onChange={(e) => handleChange(rowIndex, colIndex, e.target.value)}
                            className={`cell 
                                ${colIndex % 3 === 0 ? 'border-left-thick' : ''} 
                                ${rowIndex % 3 === 0 ? 'border-top-thick' : ''}`}
                        />
                    ))
                ))}
            </div>
            <button onClick={handleSolve}>Solve  </button>
            <button onClick={handleReset}>Reset  </button>
            <button onClick={handleClear}>Clear  </button>
            {error && <p style={{ color: 'red' }}>{error}</p>}
        </div>
    );
}