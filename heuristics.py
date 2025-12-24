def default_heuristic(board, player):
    grid = board.grid
    ROWS, COLS = board.ROWS, board.COLS
    score = 0

    ## Center control
    center_array = [grid[row][COLS // 2] for row in range(ROWS)]
    score += center_array.count(player) * 3

    ## Window scoring
    def window_score(window):
        s = 0
        if window.count(player) == 4:
            s += 100
        elif window.count(player) == 3 and window.count(0) == 1:
            s += 5
        elif window.count(player) == 2 and window.count(0) == 2:
            s += 2
        if window.count(3 - player) == 3 and window.count(0) == 1:
            s -= 4
        return s

    # Horizontal
    for row in range(ROWS):
        for col in range(COLS - 3):
            window = [grid[row][col+i] for i in range(4)]
            score += window_score(window)
    # Vertical
    for col in range(COLS):
        for row in range(ROWS - 3):
            window = [grid[row+i][col] for i in range(4)]
            score += window_score(window)
    # Diagonal down-right
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            window = [grid[row+i][col+i] for i in range(4)]
            score += window_score(window)
    # Diagonal up-right
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            window = [grid[row-i][col+i] for i in range(4)]
            score += window_score(window)
    return score