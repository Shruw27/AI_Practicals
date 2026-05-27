"""
Practical 4: N-Queens Problem using Backtracking
Subject: Artificial Intelligence
Description: Place N queens on an NxN chessboard such that no two queens
             attack each other (same row, column, or diagonal).
"""

# ========================
#    Board Setup
# ========================

n = 4

board = [[0 for i in range(n)] for j in range(n)]

# ========================
#    Safety Check
# ========================

def is_safe(row, col):

    # Check column above
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True

# ========================
#    Backtracking Solver
# ========================

def solve(row):

    if row == n:
        return True

    for col in range(n):

        if is_safe(row, col):

            board[row][col] = 1

            if solve(row + 1):
                return True

            board[row][col] = 0  # Backtrack

    return False

# ========================
#         Main
# ========================

if __name__ == "__main__":
    print(f"{n}-Queens Problem using Backtracking")
    print("=" * 35)

    if solve(0):
        print("Solution Found:\n")

        for row in board:
            line = ""
            for cell in row:
                line += " Q " if cell == 1 else " . "
            print(line)
    else:
        print("No Solution Exists")
