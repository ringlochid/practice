class Solution:
    def reverse(self, x: int) -> int:
        
        a = 0
        b = 0
        n = 1

        sign = -1 if x < 0 else 1
        x = abs(x)

        while x > 0:
            a = x%10
            b = 10*b + a
            x = x//10

        if b < -2**31 or b > 2**31 - 1:
            return 0

        return sign*b


        