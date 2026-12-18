class Solution:
    def totalNQueens(self, n: int) -> int:
        res = 0
        board = [[0 for _ in range(n)] for _ in range(n)]

        def isvalid(board, row, col):
            for i in range(row):
                if board[i][col] == 1:
                    return False
            r = row
            c = col
            while r - 1 >= 0 and r - 1 < n and c - 1 >= 0 and c - 1 < n:
                if board[r - 1][c - 1] == 1:
                    return False
                r -= 1
                c -= 1
            r = row
            c = col
            while r - 1 >= 0 and r - 1 < n and c + 1 >= 0 and c + 1 < n:
                if board[r - 1][c + 1] == 1:
                    return False
                r -= 1
                c += 1
            return True

        def place(board, row):
            nonlocal res
            if row >= n:
                res += 1
                return
            for i in range(n):
                if isvalid(board, row, i):
                    board[row][i] = 1
                    place(board, row + 1)
                board[row][i] = 0
            return
        place(board, 0)
        return res