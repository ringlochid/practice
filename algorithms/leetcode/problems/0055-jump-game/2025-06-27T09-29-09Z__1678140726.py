class Solution:
    def canJump(self, nums: List[int]) -> bool:
        g_op = 0

        for i in range(len(nums)):
            if g_op >= i:
                g_op = max(g_op, i + nums[i])
        if g_op >= (len(nums) - 1):
            return True
        else:
            return False