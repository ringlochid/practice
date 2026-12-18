class Solution:
    def countDigitOne(self, n: int) -> int:
        mem = {}

        def countOne(n):
            if n <= 0:
                return 0
            if n < 10:
                return 1
            if n in mem:
                return mem[n]
            curr_order = 10 ** math.floor(math.log10(n) + 1e-12)
            curr_multiplier = n // curr_order
            curr_residual = n % curr_order 
            curr_order_ones = curr_residual + 1 if curr_multiplier == 1 else curr_order
            mem[n] = curr_order_ones + countOne(curr_residual) + (curr_multiplier) * countOne(curr_order - 1)
            return mem[n]

        return countOne(n)