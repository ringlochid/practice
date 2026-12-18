class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        dp = [[[0] * 2 for _ in range(k + 1)] for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(k - 1, -1, -1):
                for s in range(2):
                    if s == 0:
                        dp[i][j][s] = max(dp[i + 1][j][1] - prices[i], dp[i + 1][j][0])
                    elif s == 1:
                        dp[i][j][s] = max(
                            dp[i + 1][j][1], dp[i + 1][j + 1][0] + prices[i]
                        )
        return dp[0][0][0]
