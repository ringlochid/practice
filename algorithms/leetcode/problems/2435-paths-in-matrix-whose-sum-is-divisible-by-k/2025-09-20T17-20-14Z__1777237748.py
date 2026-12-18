from typing import List


class Solution:
    def numberOfPaths(self, grid: List[List[int]], k: int) -> int:
        MOD = 1_000_000_007
        m, n = len(grid), len(grid[0])
        dp = [[0] * k for _ in range(n + 1)]

        for r in range(1, m + 1):
            new = [[0] * k for _ in range(n + 1)]
            for c in range(1, n + 1):
                val = grid[r - 1][c - 1] % k
                if r == 1 and c == 1:
                    new[c][val] = 1
                    continue
                from_top = dp[c]
                from_left = new[c - 1]

                cur = new[c]
                for v in range(k):
                    if from_top[v]:
                        cur[(v + val) % k] = (cur[(v + val) % k] + from_top[v]) % MOD
                    if from_left[v]:
                        cur[(v + val) % k] = (cur[(v + val) % k] + from_left[v]) % MOD
            dp = new

        return dp[n][0] % MOD
