class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        pass1 = nums[0]
        for i in range(1, len(nums)):
            pass1 ^= nums[i]
        i = 0
        while pass1 != 0:
            if pass1 & 1:
                break
            i += 1
            pass1 >>= 1
        a1, a2 = 0, 0
        for idx in range(len(nums)):
            if (1 << i) & nums[idx] == (1 << i):
                a1 ^= nums[idx]
            else:
                a2 ^= nums[idx]
                
        return [a1, a2]