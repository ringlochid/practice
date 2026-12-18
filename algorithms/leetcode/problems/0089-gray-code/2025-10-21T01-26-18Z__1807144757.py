class Solution:
    def grayCode(self, n: int) -> List[int]:
        res = [0, 1]
        if n == 1:
            return res
        for c in range(1, n):
            k = len(res)
            for i in range(k - 1, -1, -1):
                res.append(res[i] + (1 << c))
        return res