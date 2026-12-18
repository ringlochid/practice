class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        bits = [0] * 32
        for n in nums:
            for i in range(32):
                if (1 << i) & n:
                    bits[i] += 1
                    bits[i] %= 3
        res = 0
        for i in range(31, -1, -1):
            res = (res << 1) | (bits[i] % 3)

        return res if res < (1 << 31) else res - (1 << 32)