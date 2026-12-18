class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def sumArray(left, right):
            if left > right:
                return -math.inf
            mid = (left + right) // 2
            curr = bleft = bright = 0
            for i in range(mid - 1, left - 1, -1):
                curr += nums[i]
                bleft = max(bleft, curr)
            curr = 0
            for i in range(mid + 1, right + 1):
                curr += nums[i]
                bright = max(bright, curr)
            bsum = nums[mid] + bleft + bright
            lefthalf = sumArray(left, mid - 1)
            righthalf = sumArray(mid + 1, right)
            return max(bsum, lefthalf, righthalf)
        return sumArray(0, len(nums) - 1)
