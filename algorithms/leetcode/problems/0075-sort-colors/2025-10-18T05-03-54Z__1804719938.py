class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if not nums:
            return
        r, w, curr = 0, 0, 0

        while curr < len(nums):
            if nums[curr] == 0:
                nums[r], nums[curr] = nums[curr], nums[r]
                r += 1
                if w < r:
                    w = r
            if nums[curr] == 1:
                nums[w], nums[curr] = nums[curr], nums[w]
                w += 1
            curr += 1
