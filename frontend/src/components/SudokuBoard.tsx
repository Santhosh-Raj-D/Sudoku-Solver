// 9x9 Sudoku board component with editable cells, 
// state managed as number[][]

import { useState } from 'react';
import './SudokuBoard.css';

export default function SudokuBoard() {
    const [board, setBoard] = useState<number[][]>(Array(9).fill(null).map(() => Array(9).fill(0)));    

    const handleChange = (row: number, col: number, value: string) => {
    const num = value === '' ? 0 : parseInt(value, 10);
    if (isNaN(num) || num < 0 || num > 9) return;

    const newBoard = board.map(r => [...r]); // deep-ish copy per row
    newBoard[row][col] = num;
    setBoard(newBoard);
};

return (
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
);
}

