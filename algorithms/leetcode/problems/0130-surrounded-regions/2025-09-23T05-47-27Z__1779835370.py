class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        R, C = len(board), len(board[0])
        if R < 3 or C < 3:
            return

        def dfs(r, c, touched):
            if board[r][c] != "O":
                return True
            if r == 0 or r == R - 1 or c == 0 or c == C - 1:
                return False

            board[r][c] = "T"
            touched.append((r, c))
            return (
                dfs(r, c - 1, touched)
                and dfs(r - 1, c, touched)
                and dfs(r, c + 1, touched)
                and dfs(r + 1, c, touched)
            )

        for i in range(1, R - 1):
            for j in range(1, C - 1):
                if board[i][j] == "O":
                    touched = []
                    enclosed = dfs(i, j, touched)
                    if enclosed:
                        for r, c in touched:
                            board[r][c] = "X"
                    else:
                        for r, c in touched:
                            board[r][c] = "O"
