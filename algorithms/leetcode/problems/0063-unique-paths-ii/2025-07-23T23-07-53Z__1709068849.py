class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        mem = {}
        m = len(obstacleGrid) - 1
        n = len(obstacleGrid[0]) - 1
        r = c = 0
        def walkthrough(r,c):
            if obstacleGrid[r][c] == 1:
                return 0
            if r == m and c == n:
                return 1
            if r == m:
                for i in range(c + 1, n + 1):
                    if obstacleGrid[r][i] == 1:
                        return 0
                return 1
            if c == n:
                for i in range(r + 1, m + 1):
                    if obstacleGrid[i][c] == 1:
                        return 0
                return 1
            if (r, c) not in mem:
                mem[(r, c)] = walkthrough(r + 1, c) + walkthrough(r, c + 1)
            return mem[(r, c)]
        return walkthrough(r, c)
        