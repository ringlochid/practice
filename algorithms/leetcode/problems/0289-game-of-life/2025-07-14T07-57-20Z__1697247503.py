class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        change = set()
        for i in range(m):
            for j in range(n):
                surr = Counter()
                upper = i - 1
                lower = i + 1
                left = j - 1
                right = j + 1
                if upper < 0:
                    upper = i
                if lower > m - 1:
                    lower = i
                if left < 0:
                    left = j
                if right > n - 1:
                    right = j
                for r in range(upper, lower + 1):
                    for c in range(left, right + 1):
                        if r == i and c == j:
                            continue
                        surr[board[r][c]] += 1
                if board[i][j] == 0:
                    if 1 in surr and surr[1] == 3:
                        change.add((i, j))
                else:
                    if 1 not in surr or surr[1] < 2:
                        change.add((i, j))
                    elif surr[1] > 3:
                        change.add((i, j))
        for i, j in change:
            board[i][j] = 0 if board[i][j] == 1 else 1

        return
