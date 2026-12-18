class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        mem = {}
        m = len(grid) - 1
        n = len(grid[0]) - 1

        def helper(r, c):
            if r == m and c == n:
                return grid[r][c]
            if r == m or c == n:
                total = 0
                for i in range(r, m + 1):
                    for j in range(c, n + 1):
                        total += grid[i][j]
                return total
            if (r, c) not in mem:
                mem[(r, c)] = grid[r][c] + min(helper(r + 1, c), helper(r, c + 1))
            return mem[(r, c)]

        return helper(0, 0)
