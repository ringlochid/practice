class Solution:
    def findMin(self, nums: List[int]) -> int:
        def helper(l, r):
            if l == r:
                return nums[l]
            mid = (l + r) // 2
            if nums[mid] < nums[r]:
                return helper(l, mid)
            else:
                return helper(mid + 1, r)

        return helper(0, len(nums) - 1)
