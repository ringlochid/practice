class Solution:
    def grayCode(self, n: int) -> List[int]:
        res = [0, 1]
        if n == 1:
            return res
        for c in range(1, n):
            res += [x | (1 << c) for x in reversed(res)]
        return res