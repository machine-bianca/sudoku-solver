import solver_io

def is_valid(board, row, col, num):
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    
    for i in range(9):
        if(board[row][i] == num):
            return False
        if(board[i][col] == num):
            return False
    for i in range(3):
        for j in range(3):
            if(board[box_row+i][box_col+j] == num):
                return False
    return True

def find_empty_cell(board):
    cell = None
    for i in range(9): 
        for j in range(9): 
            if(board[i][j] == 0):
                cell = (i,j)
                break
        if(cell != None): 
            break 

    return cell
def apply_naked_singles(board, stats):
    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                continue
            count = 0
            candidate = None
            for num in range(1, 10):
                if(is_valid(board, i, j, num)):
                    count += 1
                    candidate = num
                    if(count > 1):
                        break
            if(count == 1):
                stats["naked_singles"] +=1
                board[i][j] = candidate
                return True
            
    return False

def apply_hidden_singles(board, stats):
    #scan row units
    for i in range(9):
        for num in range(1, 10):
            if num in board[i]:
                continue
            count = 0
            last_pos = None
            for j in range(9):
                #try the number in each cell of the row
                if(board[i][j] == 0 and is_valid(board, i, j, num)):
                    count += 1
                    last_pos = (i, j)
                    if(count > 1):
                        #process the next number
                        break
            if count == 1:
                board [last_pos[0]][last_pos[1]] = num
                stats['hidden_singles'] += 1
                return True
    #scan column units
    for i in range(9):
        for num in range(1, 10):
            count = 0
            last_pos = None
            found = False
            for j in range(9):
                if(board[j][i])==num:
                    found = True
                    break
                #try the number in each cell of the column
                if(board[j][i] == 0 and is_valid(board, j, i, num)):
                    count += 1
                    last_pos = (j, i)
                    if(count > 1):
                        #process the next number
                        break
            if (found):
                continue
            if count == 1:
                board [last_pos[0]][last_pos[1]] = num
                stats['hidden_singles'] += 1
                return True
    #scan box units
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            for num in range(1, 10):
                count = 0
                last_pos = None
                for k in range(3):
                    for l in range (3):
                        if(board[i + k][j + l] == num):
                            count = 2
                            break
                    #try the number in each cell of the box
                        if(board[i + k][j + l] == 0 and is_valid(board, i + k, j + l, num)):
                            count += 1
                            last_pos = (i + k, j + l)
                            if(count > 1):
                                #process the next number
                                break
                    if(count > 1):
                        break
                if(count > 1):
                    #process the next number
                    continue
                if count == 1:
                    board [last_pos[0]][last_pos[1]] = num
                    stats['hidden_singles'] += 1
                    return True
        
    return False
                
def propagate(board, stats):
    changed = True
    while(changed):
        changed = False
        changed |= apply_naked_singles(board, stats)
        changed |= apply_hidden_singles(board, stats)
    
    return board

def solve(board, stats):
    stats["calls"] += 1
    saved_board = [row[:] for row in board]
    
    propagate(board, stats)
    cell = find_empty_cell(board)
    if  cell == None:
        return True
    
    row = cell[0]
    col = cell[1]

    
    #fill the cell if it's empty
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if(solve(board, stats)):
                return True
            else:
                #backtrack
                stats['backtracks'] += 1
                board[:] = [row[:] for row in saved_board]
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
    solve(board_easy, {"calls": 0, "backtracks": 0, "hidden_singles":0, "naked_singles": 0})
    print('Easy board:')
    solver_io.print_board(board_easy)
    solve(board, {"calls": 0, "backtracks": 0, "hidden_singles":0, "naked_singles": 0})
    print('Hard board:')
    solver_io.print_board(board)