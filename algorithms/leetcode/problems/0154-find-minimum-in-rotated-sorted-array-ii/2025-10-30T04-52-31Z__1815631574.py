class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while right > left:
            mid = (left + right) // 2
            if nums[mid] == nums[left] == nums[right]:
                intermin = min(nums[mid:right])
                if intermin == nums[right]:
                    right = mid
                else:
                    return intermin
                continue
            if nums[mid] <= nums[right]:
                right = mid
            else:
                left = mid + 1

        return nums[left]