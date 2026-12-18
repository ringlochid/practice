class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        m = len(nums)
        idx = 0

        while idx < m:
            if nums[idx] == idx:
                idx += 1
                continue
            curr = nums[idx]
            if nums[curr] == curr:
                return curr
            nums[idx], nums[curr] = nums[curr], nums[idx]
