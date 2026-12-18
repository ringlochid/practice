class Solution:
    def totalNQueens(self, n: int) -> List[List[str]]:
        FULL = (1 << n) - 1

        def dfs(col, d1, d2, r=0):
            if r == n:
                return 1
            ans = 0
            free = FULL & ~(col | d1 | d2)
            while free:
                p = free & -free
                free ^= p
                ans += dfs(col | p, ((d1 | p) << 1) & FULL, (d2 | p) >> 1, r + 1)
            return ans

        return dfs(0, 0, 0, 0)
