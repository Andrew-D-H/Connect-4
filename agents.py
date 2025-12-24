import random
from heuristics import default_heuristic

class Agent:
    def __init__(self, player, heuristic=None):
        self.player = player
        self.heuristic = heuristic if heuristic else default_heuristic

    def get_move(self, board, time_limit, time_remaining):
        raise NotImplementedError

class RandomAgent(Agent):
    def get_move(self, board, time_limit, time_remaining):
        legal = board.legal_moves()
        return random.choice(legal) if legal else None

class Greedy1PlyAgent(Agent):
    def get_move(self, board, time_limit, time_remaining):
        legal = board.legal_moves()
        if not legal:
            return None
        best_move = legal[0]
        best_score = float('-inf')
        for move in legal:
            board.apply_move(move)
            score = self.heuristic(board, self.player)
            board.undo_move(move)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move

class MinimaxAgent(Agent):
    def get_move(self, board, time_limit, time_remaining):
        legal_moves = board.legal_moves()
        if not legal_moves:
            return None
        best_move = random.choice(legal_moves)
        best_score = float('-inf')
        depth = 1

        # Iterative Deepening
        while True:
            if time_remaining() <= 0:
                break
            move, score, done = self._minimax_root(board, depth, time_remaining)
            depth += 1
            if done and move is not None:
                best_move = move
                best_score = score
            if time_remaining() <= 0:
                break
        return best_move

    def _minimax_root(self, board, depth, time_remaining):
        legal_moves = board.legal_moves()
        best_score = float('-inf')
        best_move = None
        completed = True
        for move in legal_moves:
            if time_remaining() <= 0:
                completed = False
                break
            board.apply_move(move)
            score = self._minimax(board, depth - 1, False, time_remaining, float('-inf'), float('inf'))
            board.undo_move(move)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move, best_score, completed

    def _minimax(self, board, depth, maximizing, time_remaining, alpha, beta):
        winner = board.winner()
        if winner == self.player:
            return float('inf')
        elif winner == 3 - self.player:
            return float('-inf')
        elif board.is_full():
            return 0
        if depth == 0 or time_remaining() <= 0:
            return self.heuristic(board, self.player)

        legal_moves = board.legal_moves()
        if maximizing:
            value = float('-inf')
            for move in legal_moves:
                if time_remaining() <= 0:
                    break
                board.apply_move(move)
                value = max(value, self._minimax(board, depth - 1, False, time_remaining, alpha, beta))
                board.undo_move(move)
                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            return value
        else:
            value = float('inf')
            for move in legal_moves:
                if time_remaining() <= 0:
                    break
                board.apply_move(move)
                value = min(value, self._minimax(board, depth - 1, True, time_remaining, alpha, beta))
                board.undo_move(move)
                beta = min(beta, value)
                if alpha >= beta:
                    break
            return value