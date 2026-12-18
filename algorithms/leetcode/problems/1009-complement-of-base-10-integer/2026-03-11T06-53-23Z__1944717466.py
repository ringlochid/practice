class Solution:
    def bitwiseComplement(self, n: int) -> int:
        if n == 0:
            return 1
        res = 0

        for i in range(n.bit_length()):
            if (1 << i) & n == 0:
                res += 1 << i
        return res