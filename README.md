# Sudoku solver

## What it does

The solver reads two files:
```
puzzle_easy.txt
puzzle_hard.txt.
```
The content of the text files must be like the following. Each row must be on its own line. Blank lines are ignored.
```
[8, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 3, 6, 0, 0, 0, 0, 0]
[0, 7, 0, 0, 9, 0, 2, 0, 0]
[0, 5, 0, 0, 0, 7, 0, 0, 0]
[0, 0, 0, 0, 4, 5, 7, 0, 0]
[0, 0, 0, 1, 0, 0, 0, 3, 0]
[0, 0, 1, 0, 0, 0, 0, 6, 8]
[0, 0, 8, 5, 0, 0, 0, 1, 0]
[0, 9, 0, 0, 0, 0, 4, 0, 0]
```
When main.py is run, it first reads the content of the two files and uses the brute force solver and another solver that uses naked singles and hidden singles as well as guessing to solve the sudoku puzzle. Then, it produces the following output:
```
--------------------------------------------------------------------------------
Easy puzzle with brute force solver:
Solved with stats: {'calls': 168, 'backtracks': 34}
Time taken: 0.000695 seconds
--------------------------------------------------------------------------------
Easy puzzle with constraint propagation solver:
Solved with stats: {'calls': 1, 'backtracks': 0, 'hidden_singles': 20, 'naked_singles': 20}
Time taken: 0.001009 seconds
--------------------------------------------------------------------------------
Hard puzzle with brute force solver:
Solved with stats: {'calls': 72097, 'backtracks': 49498}
Time taken: 0.230935 seconds
--------------------------------------------------------------------------------
Hard puzzle with constraint propagation solver:
Solved with stats: {'calls': 50, 'backtracks': 36, 'hidden_singles': 562, 'naked_singles': 485}
Time taken:  0.112145 seconds
```
To see the solved puzzle in either the brute force method or the contraint propagation method, run the command:

### Brute force method
```
python solver_brute.py
```
### Constraint propagation method
```
python solver.py
```
The output will look like so:
```
[5, 6, 1, 7, 9, 4, 2, 8, 3]                                 
[2, 7, 3, 1, 8, 6, 4, 9, 5]
[8, 9, 4, 2, 3, 5, 6, 7, 1]
[9, 1, 2, 6, 5, 8, 3, 4, 7]
[7, 4, 8, 3, 1, 9, 5, 2, 6]
[3, 5, 6, 4, 7, 2, 8, 1, 9]
[4, 3, 7, 8, 6, 1, 9, 5, 2]
[6, 8, 5, 9, 2, 7, 1, 3, 4]
[1, 2, 9, 5, 4, 3, 7, 6, 8]
```
## How to install venv
1. Create venv in the project folder. (Do this just once.)
```
python -m venv .venv
```
2. Activate venv (Do this every session)
### On Windows:
```
.venv\Scripts\activate
```
### On Mac/Linux:
```
source .venv/bin/activate
```
3. If windows powershell gives securityError, run the following command to unblock it
```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
## How to use it
Simply run the following on the powershell:
```
python main.py
```