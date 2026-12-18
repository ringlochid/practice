class Solution:
    def numOfWays(self, n: int) -> int:
        MOD = 1e9 + 7
        DP = [[0] * 2 for _ in range(n)]

        DP[0][0], DP[0][1] = 6, 6

        for i in range(1, n):
            DP[i][0] = (DP[i - 1][0] * 2) % MOD + (DP[i - 1][1] * 2) % MOD
            DP[i][1] = (DP[i - 1][0] * 2) % MOD + (DP[i - 1][1] * 3) % MOD

        return int((DP[n - 1][0] + DP[n - 1][1]) % MOD)
