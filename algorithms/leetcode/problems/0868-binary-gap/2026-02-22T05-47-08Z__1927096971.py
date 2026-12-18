class Solution:
    def binaryGap(self, n: int) -> int:
        res = 0
        low = -1

        for i in range(32):
            if (1 << i) & n == 0:
                continue
            if low == -1:
                low = i
            else:
                res = max(res, i - low)
                low = i
        return res