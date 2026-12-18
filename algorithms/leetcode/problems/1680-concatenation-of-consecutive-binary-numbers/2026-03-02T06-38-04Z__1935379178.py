class Solution:
    def concatenatedBinary(self, n: int) -> int:
        MODULI = 10**9 + 7
        res = 0
        for i in range(1, n + 1):
            res = ((res * (2 ** i.bit_length())) % MODULI + i) % MODULI

        return res
