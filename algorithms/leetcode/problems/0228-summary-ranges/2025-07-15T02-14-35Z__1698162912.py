class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        def summary(start, end):
            return (
                str(nums[start])
                if start == end
                else str(nums[start]) + "->" + str(nums[end])
            )

        res = []
        start = 0
        end = 0
        while end < len(nums):
            while end + 1 < len(nums) and nums[end + 1] - nums[end] == 1:
                end += 1
            res.append(summary(start, end))
            start = end + 1
            end += 1
        return res