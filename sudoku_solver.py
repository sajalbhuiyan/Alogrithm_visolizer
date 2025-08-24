import tkinter as tk
from tkinter import messagebox

class SudokuSolver:
    def __init__(self, master):
        self.master = master
        self.master.title("Sudoku Solver")

        self.board = [[0 for _ in range(9)] for _ in range(9)]  # Initialize 9x9 grid
        self.cells = [[None for _ in range(9)] for _ in range(9)]  # Grid for displaying UI
        self.create_grid()

        self.solve_button = tk.Button(master, text="Solve Sudoku", command=self.solve_sudoku)
        self.solve_button.grid(row=9, column=0, columnspan=9)

    def create_grid(self):
        """Create a 9x9 grid of entry fields."""
        for r in range(9):
            for c in range(9):
                entry = tk.Entry(self.master, width=3, font=('Arial', 18), borderwidth=2, relief="solid",
                                 justify="center")
                entry.grid(row=r, column=c, padx=5, pady=5)
                self.cells[r][c] = entry
                self.cells[r][c].bind("<FocusOut>", self.update_board)

    def update_board(self, event=None):
        """Update the board array based on the entries in the grid."""
        for r in range(9):
            for c in range(9):
                value = self.cells[r][c].get()
                if value.isdigit() and 1 <= int(value) <= 9:
                    self.board[r][c] = int(value)
                else:
                    self.board[r][c] = 0

    def solve_sudoku(self):
        """Solve the Sudoku puzzle using the backtracking algorithm."""
        if self.solve():
            self.update_grid()
            messagebox.showinfo("Success", "Sudoku Solved!")
        else:
            messagebox.showerror("Error", "No solution exists")

    def solve(self):
        """Backtracking algorithm to solve Sudoku."""
        for r in range(9):
            for c in range(9):
                if self.board[r][c] == 0:  # Find an empty cell
                    for num in range(1, 10):
                        if self.is_valid(r, c, num):  # Check if num is valid
                            self.board[r][c] = num
                            if self.solve():  # Recursively try to solve with this number
                                return True
                            self.board[r][c] = 0  # Backtrack if it didn't work
                    return False
        return True

    def is_valid(self, r, c, num):
        """Check if placing num at board[r][c] is valid."""
        # Check row
        for i in range(9):
            if self.board[r][i] == num:
                return False
        # Check column
        for i in range(9):
            if self.board[i][c] == num:
                return False
        # Check 3x3 sub-grid
        start_row, start_col = 3 * (r // 3), 3 * (c // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if self.board[i][j] == num:
                    return False
        return True

    def update_grid(self):
        """Update the grid UI to reflect the solved board."""
        for r in range(9):
            for c in range(9):
                self.cells[r][c].delete(0, tk.END)
                if self.board[r][c] != 0:
                    self.cells[r][c].insert(tk.END, str(self.board[r][c]))


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuSolver(root)
    root.mainloop()
