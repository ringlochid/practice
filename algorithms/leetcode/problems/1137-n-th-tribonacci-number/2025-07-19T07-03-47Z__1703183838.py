class Solution:
    def tribonacci(self, n: int) -> int:
        mem = {}
        def helper(k):
            if k == 0:
                return 0
            if k == 1 or k == 2:
                return 1
            if k not in mem:
                mem[k] = helper(k - 1) + helper(k - 2) + helper(k - 3)
            return mem[k]
        return helper(n)