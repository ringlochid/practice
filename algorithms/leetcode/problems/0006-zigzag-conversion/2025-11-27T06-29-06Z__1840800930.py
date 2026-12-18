class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        MOD = 2 * numRows - 2
        k = len(s)
        sections = (k // MOD) + 1
        res = []
        mid = numRows
        for i in range(mid):
            for j in range(sections):
                if i == 0 or i == mid - 1:
                    if i + j * MOD < k:
                        res.append(s[i + j * MOD])
                else:
                    if i + j * MOD < k:
                        res.append(s[i + j * MOD])
                    if (MOD - i) + j * MOD < k:
                        res.append(s[(MOD - i) + j * MOD])
        return "".join(res)
