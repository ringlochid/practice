class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        x = 0
        for v in nums:
            x ^= v
        diff = x & -x
        a = b = 0
        for v in nums:
            if v & diff:
                a ^= v
            else:
                b ^= v
        return [a, b]
