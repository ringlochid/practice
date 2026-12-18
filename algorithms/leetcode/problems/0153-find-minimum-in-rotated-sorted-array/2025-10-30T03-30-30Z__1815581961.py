class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        def helper(left, right):
            if nums[right] > nums[left]:
                right = left
                left = 0
            if left == right:
                return nums[left]
            if right - left == 1:
                return min(nums[right], nums[left])
            mid = (left + right) // 2
            if nums[mid] < nums[right]:
                return helper(left, mid)
            if nums[mid] > nums[right]:
                return helper(mid, right)

        return helper(l, r)
