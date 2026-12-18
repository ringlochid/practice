class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        padded_nums = [-math.inf] + nums + [-math.inf]
        n = len(padded_nums)
        left, right = 1, n - 2

        while left != right:
            mid = (left + right) // 2
            left_inc = padded_nums[mid - 1] > padded_nums[mid]
            right_inc = padded_nums[mid + 1] > padded_nums[mid]

            if not left_inc and not right_inc:
                return mid - 1
            if left_inc:
                right = mid - 1
            else:
                left = mid + 1
        return left - 1
