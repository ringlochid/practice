class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def clean(nums: list[int]):
            if len(nums) == 0:
                return []
            if nums[0] <= 0:
                return clean(nums[1:])
            if nums[len(nums) - 1] <= 0:
                return clean(nums[: len(nums) - 1])
            else:
                return nums

        if len(nums) == 0:
            return 0
        elif len(nums) == 1:
            return nums[0]
        elif all(i <= 0 for i in nums):
            b = nums[0]
            for i in nums:
                if i > b:
                    b = i
            return b

        nums = clean(nums)
        s1 = s2 = 0
        for i in nums:
            s1 += i
            if s1 <= 0:
                s1 = 0
            if s2 < s1:
                s2 = s1
        return s2
