class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        sign = "-" if (numerator < 0) ^ (denominator < 0) else ""
        n, d = abs(numerator), abs(denominator)

        q, rem = divmod(n, d)
        res = list(sign + str(q))
        if rem:
            res.append('.')

        pos = {}

        while rem:
            if rem in pos:
                idx = pos[rem]
                res.insert(idx, '(')
                res.append(')')
                return ''.join(res)
            pos[rem] = len(res)
            q, rem = divmod(rem * 10, d)
            res.append(str(q))
        return ''.join(res)