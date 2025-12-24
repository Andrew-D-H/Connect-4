class Board:
    ROWS, COLS = 6, 7

    def __init__(self):
        self.grid = [[0 for _ in range(self.COLS)] for _ in range(self.ROWS)]
        self.moves = []
        self.current_player = 1

    def copy(self):
        import copy
        return copy.deepcopy(self)

    def legal_moves(self):
        return [c for c in range(self.COLS) if self.grid[0][c] == 0]

    def apply_move(self, col):
        for row in reversed(range(self.ROWS)):
            if self.grid[row][col] == 0:
                self.grid[row][col] = self.current_player
                self.moves.append(col)
                self.current_player = 3 - self.current_player
                return True
        return False  # Illegal move

    def undo_move(self, col):
        for row in range(self.ROWS):
            if self.grid[row][col] != 0:
                self.grid[row][col] = 0
                self.moves.pop()
                self.current_player = 3 - self.current_player
                return

    def is_full(self):
        return all(self.grid[0][c] != 0 for c in range(self.COLS))

    def winner(self):
        """Returns 1 or 2 if a player has won, 0 otherwise."""
        for row in range(self.ROWS):
            for col in range(self.COLS):
                player = self.grid[row][col]
                if player == 0:
                    continue
                # Horizontal
                if col + 3 < self.COLS and all(self.grid[row][col + i] == player for i in range(4)):
                    return player
                # Vertical
                if row + 3 < self.ROWS and all(self.grid[row + i][col] == player for i in range(4)):
                    return player
                # Diagonal down-right
                if row + 3 < self.ROWS and col + 3 < self.COLS and all(self.grid[row + i][col + i] == player for i in range(4)):
                    return player
                # Diagonal up-right
                if row - 3 >= 0 and col + 3 < self.COLS and all(self.grid[row - i][col + i] == player for i in range(4)):
                    return player
        return 0

    def print_board(self):
        """Prints the board to the console."""
        symbols = {0: ".", 1: "X", 2: "O"}
        for row in self.grid:
            print("| " + " ".join(symbols[cell] for cell in row) + " |")
        print("  " + " ".join(str(c) for c in range(self.COLS)))
        print()
