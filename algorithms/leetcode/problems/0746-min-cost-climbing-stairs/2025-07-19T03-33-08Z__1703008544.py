class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp0, dp1 = 0, 0
        for c in cost:
            dp = c + min(dp0, dp1)
            dp0 = dp1
            dp1 = dp
        return min(dp0, dp1)
