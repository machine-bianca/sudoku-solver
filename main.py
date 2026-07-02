import solver_io, solver, solver_brute, time

if(__name__ == "__main__"):

    print("-"*80)
    print("Easy puzzle with brute force solver:")

    start = time.perf_counter()
    stats={"calls": 0, "backtracks": 0}
    solver_brute.solve(solver_io.load_board("puzzle_easy.txt"),
                       stats=stats)
    end = time.perf_counter()
    print('Solved with stats:', stats)
    print(f"Time taken: {end - start:.6f} seconds")
    
    print("-"*80)
    print("Easy puzzle with constraint propagation solver:")

    start = time.perf_counter()
    stats = {"calls": 0, "backtracks": 0, "hidden_singles":0, "naked_singles": 0}
    solver.solve(solver_io.load_board("puzzle_easy.txt"), 
                 stats)
    end = time.perf_counter()
    print('Solved with stats:', stats)
    print(f"Time taken: {end - start:.6f} seconds")
    
    print("-"*80)
    print("Hard puzzle with brute force solver:")

    start = time.perf_counter()
    stats={"calls": 0, "backtracks": 0}
    solver_brute.solve(solver_io.load_board("puzzle_hard.txt"),
                       stats=stats)
    end = time.perf_counter()
    print('Solved with stats:', stats)
    print(f"Time taken: {end - start:.6f} seconds")
    
    print("-"*80)
    print("Hard puzzle with constraint propagation solver:")

    start = time.perf_counter()
    stats = {"calls": 0, "backtracks": 0, "hidden_singles":0, "naked_singles": 0}
    solver.solve(solver_io.load_board("puzzle_hard.txt"),
                 stats)
    end = time.perf_counter()
    print('Solved with stats:', stats)
    print(f"Time taken:  {end - start:.6f} seconds")
