import solver_io

def is_valid(board, row, col, num):
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    
    if (num in board[row]):
        #print(str(num), 'is in the row')
        return False
    columns = [board_row[col] for board_row in board]
    if(num in columns):
        #print(str(num), 'is in the column')
        return False
    subgrid_rows = board[box_row:box_row + 3]
    subgrid = [subgrid_row[box_col:box_col+3] for subgrid_row in subgrid_rows]
    if(any(num in sub for sub in subgrid)):
        #print(str(num), 'is in the subgrid')
        return False
    
    return True

def solve(board, index=0, stats=None):
    
    stats["calls"] += 1

    if index == 81:
        return True

    row = index // 9
    col = index % 9
    
    #fill the cell if it's empty
    if board[row][col] != 0:
        return solve(board, index + 1, stats)
    
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if(solve(board, index + 1, stats)):
                return True
            else:
                #backtrack
                stats['backtracks'] += 1
                board[row][col] = 0

    return False

if(__name__ == "__main__"):
    board_easy = [
    [0, 0, 0, 0, 0, 4, 2, 8, 0],
    [0, 7, 0, 1, 8, 0, 4, 9, 5],
    [0, 0, 4, 2, 0, 0, 6, 0, 1],
    [0, 1, 0, 0, 0, 8, 3, 4, 7],
    [7, 0, 8, 0, 1, 0, 5, 0, 6],
    [3, 5, 6, 4, 0, 0, 0, 1, 0],
    [4, 0, 7, 0, 0, 1, 9, 0, 0],
    [6, 8, 5, 0, 2, 7, 0, 3, 0],
    [0, 2, 9, 5, 0, 0, 0, 0, 0]
    ]
    board = [
    [8, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 6, 0, 0, 0, 0, 0],
    [0, 7, 0, 0, 9, 0, 2, 0, 0],
    [0, 5, 0, 0, 0, 7, 0, 0, 0],
    [0, 0, 0, 0, 4, 5, 7, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 3, 0],
    [0, 0, 1, 0, 0, 0, 0, 6, 8],
    [0, 0, 8, 5, 0, 0, 0, 1, 0],
    [0, 9, 0, 0, 0, 0, 4, 0, 0]
    ]
    stats = {"calls": 0, "backtracks": 0}
    solve(board_easy, stats=stats)
    print('Easy board:')
    solver_io.print_board(board_easy)
    solve(board, stats=stats)
    print('Hard board:')
    solver_io.print_board(board)