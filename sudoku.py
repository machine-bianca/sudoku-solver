board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 0, 5, 0, 0, 0],
    [0, 0, 9, 0, 0, 0, 1, 4, 5],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 2, 3, 4, 5, 6, 7, 8, 9]
]
def print_board(board):
    for row in board:
        print(row)
    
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
    
def solve(board, index=0):
    if index == 0:
        print('Puzzle starts')
        print_board(board)

    if index == 81:
        print('Puzzle is solved!')
        print_board(board)
        
        return True

    row = index // 9
    col = index % 9
    
    #fill the cell if it's empty
    if board[row][col] != 0:
        return solve(board, index + 1)
    
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if(solve(board, index + 1)):
                return True
            else:
                #backtrack
                board[row][col] = 0

    return False

if(__name__ == "__main__"):
    (solve(board))