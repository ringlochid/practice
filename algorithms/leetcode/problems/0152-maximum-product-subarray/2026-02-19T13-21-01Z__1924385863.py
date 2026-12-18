class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx = 1
        mn = 1
        res = -math.inf

        n = len(nums)

        for i in range(n):
            curr = nums[i]
            pmx = mx
            mx = max(curr, mx * curr, mn * curr)
            mn = min(curr, pmx * curr, mn * curr)
            res = max(res, mx)
        return res
            