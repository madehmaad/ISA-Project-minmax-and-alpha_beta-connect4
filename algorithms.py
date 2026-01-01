import math
import random
from state import State

AI = 2
HUMAN = 1

WIN_SCORE = 10000

def evaluation(state, piece):
    opponent = HUMAN if piece == AI else AI

    if state.check_win(piece):
        return WIN_SCORE
    if state.check_win(opponent):
        return -WIN_SCORE

    score = 0
    score += 50 * count_in_a_row(state, piece, 3)
    score += 10 * count_in_a_row(state, piece, 2)
    score -= 80 * count_in_a_row(state, opponent, 3)
    score -= 20 * count_in_a_row(state, opponent, 2)

    return score


def count_in_a_row(state, piece, length):
    count = 0
    board = state.board

    for r in range(state.ROWS):
        for c in range(state.COLS):
            if c + length <= state.COLS and all(board[r, c+i] == piece for i in range(length)):
                count += 1
            if r + length <= state.ROWS and all(board[r+i, c] == piece for i in range(length)):
                count += 1
            if r + length <= state.ROWS and c + length <= state.COLS and all(board[r+i, c+i] == piece for i in range(length)):
                count += 1
            if r - length + 1 >= 0 and c + length <= state.COLS and all(board[r-i, c+i] == piece for i in range(length)):
                count += 1
    return count


def minimax(state, depth, maximizing):
    valid_cols = state.get_valid_locations()

    if depth == 0 or state.is_terminal():
        if not valid_cols:
            return None, evaluation(state, AI)
        return random.choice(valid_cols), evaluation(state, AI)

    if maximizing:
        best_val = -math.inf
        best_col = random.choice(valid_cols)

        for col in valid_cols:
            child = State(state.board, state.last_move)
            child.drop_piece(col, AI)
            _, val = minimax(child, depth-1, False)
            if val > best_val:
                best_val = val
                best_col = col
        return best_col, best_val

    else:
        best_val = math.inf
        best_col = random.choice(valid_cols)

        for col in valid_cols:
            child = State(state.board, state.last_move)
            child.drop_piece(col, HUMAN)
            _, val = minimax(child, depth-1, True)
            if val < best_val:
                best_val = val
                best_col = col
        return best_col, best_val


def alpha_beta(state, depth, alpha, beta, maximizing):
    valid_cols = state.get_valid_locations()

    if depth == 0 or state.is_terminal():
        if not valid_cols:
            return None, evaluation(state, AI)
        return random.choice(valid_cols), evaluation(state, AI)

    if maximizing:
        best_col = random.choice(valid_cols)
        value = -math.inf

        for col in valid_cols:
            child = State(state.board, state.last_move)
            child.drop_piece(col, AI)
            _, score = alpha_beta(child, depth-1, alpha, beta, False)

            if score > value:
                value = score
                best_col = col

            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value

    else:
        best_col = random.choice(valid_cols)
        value = math.inf

        for col in valid_cols:
            child = State(state.board, state.last_move)
            child.drop_piece(col, HUMAN)
            _, score = alpha_beta(child, depth-1, alpha, beta, True)

            if score < value:
                value = score
                best_col = col

            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value
