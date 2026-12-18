class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        n = len(triangle)

        @cache
        def dfs(r, c):
            if r == n - 1:
                return triangle[r][c]
            return min(triangle[r][c] + dfs(r + 1, c), triangle[r][c] + dfs(r + 1, c + 1))
        return dfs(0,0)