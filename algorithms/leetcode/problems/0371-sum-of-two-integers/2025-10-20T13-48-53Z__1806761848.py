class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0
        for i in range(32):
            ai = (a >> i) & 1
            bi = (b >> i) & 1
            s = ai ^ bi ^ carry
            carry = (ai & bi) | (carry & (ai ^ bi))
            res |= s << i
        return res if res <= 0x7FFFFFFF else res - (1 << 32)
