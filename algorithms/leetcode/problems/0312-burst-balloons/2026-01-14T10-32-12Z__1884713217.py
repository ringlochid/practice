class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)
        DP = [[0 for _ in range(n)] for _ in range(n)]
        for offset in range(2, n):
            for l in range(n - offset):
                r = l + offset
                DP[l][r] = max((DP[l][m] + DP[m][r] + nums[l] * nums[m] * nums[r]) for m in range(l + 1, r))
        return DP[0][n - 1]
