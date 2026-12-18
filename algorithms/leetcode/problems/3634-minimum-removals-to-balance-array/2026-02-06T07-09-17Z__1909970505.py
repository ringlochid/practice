class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        if len(nums) == 1:
            return 0

        nums.sort()

        p1, p2 = 0, 0
        res = math.inf

        while p2 < len(nums) - 1:
            if nums[p2 + 1] <= k * nums[p1]:
                p2 += 1
            else:
                res = min(res, len(nums) - p2 - 1 + p1)
                p1 += 1

        res = min(res, len(nums) - p2 - 1 + p1)
        return res