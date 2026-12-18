from functools import lru_cache

class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        nums_counter = Counter(nums)
        points = {k: k * nums_counter[k] for k in nums_counter}
        sorted_nums = sorted(set(nums))  # fix & simplify

        @lru_cache(maxsize=None)
        def helper(m):
            if m == 0:
                return 0
            if m == 1:
                return points[sorted_nums[0]]
            gain = points[sorted_nums[m - 1]]
            if sorted_nums[m - 1] - 1 != sorted_nums[m - 2]:
                return gain + helper(m - 1)
            return max(gain + helper(m - 2), helper(m - 1))

        return helper(len(sorted_nums))