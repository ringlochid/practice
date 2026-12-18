class Solution:
    def projectionArea(self, grid: List[List[int]]) -> int:
        xy, zx, zy = 0, 0, 0
        n, m = len(grid), len(grid[0])
        mx_col = [0 for _ in range(m)]
        mx_row = [0 for _ in range(n)]

        for i in range(n):
            for j in range(m):
                mx_row[i] = max(mx_row[i], grid[i][j])
                mx_col[j] = max(mx_col[j], grid[i][j])
                xy += 0 if grid[i][j] == 0 else 1
        zx = sum(mx_col)
        zy = sum(mx_row)
        return xy + zx + zy