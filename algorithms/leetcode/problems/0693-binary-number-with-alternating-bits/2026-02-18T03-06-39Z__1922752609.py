class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        n &= 0xffffffff
        leading_shift = 0
        for i in range(1, 32):
            if (1 << i) & n == (1 << i):
                leading_shift = i
        if leading_shift == 0:
            return True
        for i in range(leading_shift):
            curr = 3 << i
            if curr & n == curr or curr & n == 0:
                return False
        return True
        