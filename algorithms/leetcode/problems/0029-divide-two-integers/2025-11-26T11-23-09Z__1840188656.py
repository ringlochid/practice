class Solution:
    def bitsum(self, a, b):
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        a &= MASK
        b &= MASK
        while b:
            carry = (a & b) << 1
            a = (a ^ b) & MASK
            b = carry & MASK

        return a if a <= MAX_INT else ~(a ^ MASK)

    def divide(self, dividend: int, divisor: int) -> int:
        if divisor == 0:
            raise ZeroDivisionError

        INT_MIN, INT_MAX = -(2**31), 2**31 - 1
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negsign = (dividend < 0) ^ (divisor < 0)

        a = abs(dividend)
        b = abs(divisor)
        quotient = 0

        for i in range(31, -1, -1):
            if (b << i) <= a:
                a = self.bitsum(a, -(b << i))  # a -= (b << i)
                quotient |= 1 << i

        return -quotient if negsign else quotient
