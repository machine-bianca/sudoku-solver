import ast

def print_board(board):
    for row in board:
        print(row)
        
def load_board(file_path): 
    with open(file_path) as f:
        return [ast.literal_eval(line.strip()) for line in f if line.strip()]

if(__name__ == "__main__"):
    print_board(load_board("puzzle_easy.txt"))