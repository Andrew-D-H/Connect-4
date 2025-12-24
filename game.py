from board import Board

def print_board(board):
    board.print_board()

def get_human_move(board):
    legal = board.legal_moves()
    while True:
        try:
            col = int(input(f"Player {board.current_player}, choose column ({', '.join(map(str, legal))}): "))
            if col in legal:
                return col
            print("Column full or out of range. Try again.")
        except ValueError:
            print("Invalid input, enter a valid column number.")

def play_game(agent1, agent2, start_player=1, per_move_seconds=2.0, render=True):
    import time
    board = Board()
    agents = {1: agent1, 2: agent2}
    board.current_player = start_player

    move_history = []

    while not board.is_full() and board.winner() == 0:
        if render:
            print_board(board)
        agent = agents[board.current_player]
        legal_moves = board.legal_moves()

        try:
            if agent is None:  # Human
                move = get_human_move(board)
            else:
                start = time.time()
                deadline = start + per_move_seconds
                def time_remaining():
                    return max(0, deadline - time.time())
                move = agent.get_move(board.copy(), per_move_seconds, time_remaining)
                print(f"Player {board.current_player} (AI) selects column {move}")

            if move not in legal_moves:
                # Agent error or bad human input (shouldn't happen for human)
                print(f"Warning: Illegal move ({move}) chosen by Player {board.current_player}. Random legal move picked instead.")
                move = legal_moves[0] if legal_moves else None

        except Exception as e:
            print(f"Error during move selection for Player {board.current_player}: {e}")
            move = legal_moves[0] if legal_moves else None

        if move is None:
            print(f"No legal moves available for Player {board.current_player}. Skipping turn.")
            board.current_player = 3 - board.current_player
            continue

        successful_move = board.apply_move(move)
        if not successful_move:
            print("Board refused move (unexpected). Skipping turn.")
            continue

        move_history.append((board.current_player, move))

    if render:
        print_board(board)
    win = board.winner()
    if win != 0:
        print(f"Player {win} wins!")
        return win
    else:
        print("It's a draw.")
        


