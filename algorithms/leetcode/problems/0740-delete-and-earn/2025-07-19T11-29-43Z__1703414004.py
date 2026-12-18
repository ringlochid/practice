class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        nums_counter = Counter(nums)
        points = {k: k * nums_counter[k] for k in nums_counter}
        sorted_nums = sorted(set(nums))
        memo = {}

        def helper(m):
            if m == 0:
                return 0
            if m == 1:
                return points[sorted_nums[0]]
            if m in memo:
                return memo[m]

            gain = points[sorted_nums[m - 1]]
            if sorted_nums[m - 1] - 1 != sorted_nums[m - 2]:
                memo[m] = gain + helper(m - 1)
            else:
                memo[m] = max(gain + helper(m - 2), helper(m - 1))
            return memo[m]

        return helper(len(sorted_nums))
