class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        mem = {}
        cost = [0] + cost + [0]

        def helper(start):
            if start > len(cost) - 1:
                return 0
            if start <= len(cost) - 1 and start >= len(cost) - 3:
                return cost[start]
            if start not in mem:
                mem[start] = cost[start] + min(helper(start + 1), helper(start + 2))
            return mem[start]
        return helper(0)
