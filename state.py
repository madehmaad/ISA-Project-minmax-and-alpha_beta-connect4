import numpy as np

class State:
    ROWS = 6
    COLS = 7

    def __init__(self, board=None, last_move=None):
        if board is None:
            self.board = np.zeros((self.ROWS, self.COLS), dtype=int)
            self.last_move = None
        else:
            self.board = np.copy(board)
            self.last_move = last_move

    def get_valid_locations(self):
        return [c for c in range(self.COLS) if self.board[0][c] == 0]

    def drop_piece(self, col, piece):
        if col is None or not isinstance(col, int):
            return False

        for r in range(self.ROWS - 1, -1, -1):
            if self.board[r, col] == 0:
                self.board[r, col] = piece
                self.last_move = (r, col)
                return True
        return False

    def check_win(self, piece):
        if self.last_move is None:
            return False

        r, c = self.last_move
        directions = [(0,1),(1,0),(1,1),(1,-1)]

        for dr, dc in directions:
            count = 1
            for i in range(1,4):
                nr, nc = r+dr*i, c+dc*i
                if 0 <= nr < self.ROWS and 0 <= nc < self.COLS and self.board[nr,nc] == piece:
                    count += 1
                else:
                    break

            for i in range(1,4):
                nr, nc = r-dr*i, c-dc*i
                if 0 <= nr < self.ROWS and 0 <= nc < self.COLS and self.board[nr,nc] == piece:
                    count += 1
                else:
                    break

            if count >= 4:
                return True
        return False

    def is_terminal(self):
        return self.check_win(1) or self.check_win(2) or len(self.get_valid_locations()) == 0

    def display(self):
        for row in self.board:
            print("|", end="")
            for cell in row:
                if cell == 0: print(" . ", end="")
                elif cell == 1: print(" X ", end="")
                else: print(" O ", end="")
            print("|")
        print(" ---------------------")
        print("   0  1  2  3  4  5  6 \n")