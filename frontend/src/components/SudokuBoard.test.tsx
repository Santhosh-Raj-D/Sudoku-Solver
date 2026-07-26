import { describe, it, expect, beforeEach, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import SudokuBoard from './SudokuBoard';

beforeEach(() => {
    global.fetch = vi.fn();
});

describe('SudokuBoard', () => {
    it('renders a 9x9 grid of input cells', () => {
        render(<SudokuBoard />);

        const cells = screen.getAllByRole('textbox');

        expect(cells).toHaveLength(81);
    });

    it('allows typing a digit into a cell', async () => {
        const user = userEvent.setup();

        render(<SudokuBoard />);

        const cells = screen.getAllByRole('textbox');
        const firstCell = cells[0];

        await user.type(firstCell, '5');

        expect(firstCell).toHaveValue('5');
    });

    it('clears the board when Clear is clicked', async () => {
        const user = userEvent.setup();

        render(<SudokuBoard />);

        const cells = screen.getAllByRole('textbox');
        const firstCell = cells[0];

        // Type a digit into the first cell
        await user.type(firstCell, '5');

        // Confirm the digit was entered
        expect(firstCell).toHaveValue('5');

        // Find and click the Clear button
        const clearButton = screen.getByRole(
            'button',
            {
                name: /clear/i,
            }
        );

        await user.click(clearButton);

        // Confirm the cell is empty after clearing
        expect(firstCell).toHaveValue('');
    });

    it('solves the board when Solve is clicked', async () => {
        const user = userEvent.setup();

        // Create a fake solved Sudoku board
        const fakeSolution = Array(9)
            .fill(null)
            .map((_, r) =>
                Array(9)
                    .fill(null)
                    .map(
                        (_, c) =>
                            ((r * 9 + c) % 9) + 1
                    )
            );

        // Mock a successful API response
        (global.fetch as any).mockResolvedValueOnce({
            ok: true,
            json: async () => ({
                solution: fakeSolution,
            }),
        });

        render(<SudokuBoard />);

        // Select only the "Solve" button,
        // not "Solve (Visualize)"
        const solveButton = screen.getByRole(
            'button',
            {
                name: /^solve$/i,
            }
        );

        await user.click(solveButton);

        // Verify the Solve API was called
        expect(global.fetch).toHaveBeenCalledWith(
            'http://127.0.0.1:8000/api/solve/',
            expect.objectContaining({
                method: 'POST',
            })
        );

        // Get the updated Sudoku cells
        const cells = screen.getAllByRole('textbox');

        // Verify the first cell contains
        // the first value from the fake solution
        expect(cells[0]).toHaveValue('1');
    });

    it('shows an error message when the board is invalid', async () => {
        const user = userEvent.setup();

        // Mock a failed API response
        (global.fetch as any).mockResolvedValueOnce({
            ok: false,
            json: async () => ({
                error: 'Invalid board: conflicting values present.',
            }),
        });

        render(<SudokuBoard />);

        // Select only the "Solve" button,
        // not "Solve (Visualize)"
        const solveButton = screen.getByRole(
            'button',
            {
                name: /^solve$/i,
            }
        );

        await user.click(solveButton);

        // Wait for the error message to appear
        expect(
            await screen.findByText(/invalid board/i)
        ).toBeInTheDocument();
    });
});