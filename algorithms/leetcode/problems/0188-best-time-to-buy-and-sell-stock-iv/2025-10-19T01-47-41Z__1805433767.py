class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        mem = {}

        def helper(p, pri, n):
            if n == 0 or p == len(prices):
                return 0
            if (p, pri, n) in mem:
                return mem[(p, pri, n)]
            mem[(p, pri, n)] = max(
                helper(p + 1, math.inf, n - 1) + prices[p] - pri,
                helper(p + 1, min(pri, prices[p]), n),
            )
            return mem[(p, pri, n)]

        return helper(0, math.inf, k)
