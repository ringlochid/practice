class Solution:
    def addBinary(self, a: str, b: str) -> str:
        n = len(a)
        m = len(b)
        k = max(n, m)
        res = []
        carry = 0

        a = "0" * (k - n) + a
        b = "0" * (k - m) + b

        for i in range(k - 1, -1, -1):
            x = int(a[i])
            y = int(b[i])
            curr = x + y + carry
            carry = 1 if curr >= 2 else 0
            res.append(str(curr % 2))

        if carry:
            res.append("1")

        return "".join(res[::-1])
