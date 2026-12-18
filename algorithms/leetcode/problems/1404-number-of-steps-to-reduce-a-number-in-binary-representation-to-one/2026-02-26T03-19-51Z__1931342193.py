class Solution:
    def numSteps(self, s: str) -> int:
        n = len(s)
        p = n - 1
        res = 0
        carry = 0

        while p != 0:
            curr = (carry + int(s[p])) % 2
            if curr == 0:
                res += 1
            else:
                res += 2
                carry = 1
            p -= 1

        if carry == 1 and s[0] == "1":
            res += 1

        return res
