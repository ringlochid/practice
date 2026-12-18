class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}

        def helper(index):
            if index == 0:
                return nums[index]
            if index == 1:
                return max(nums[index - 1], nums[index])
            if index not in cache:
                cache[index] = max(helper(index - 1), helper(index - 2) + nums[index])
            return cache[index]
        return helper(len(nums) - 1)
