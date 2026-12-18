class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m == 1 or n == 1:
            return 1
        mem = {}

        def helper(m, n):
            if m == 0 and n == 0:
                return 0
            if m == 0 or n == 0:
                return 1
            if (m, n) not in mem:
                mem[(m, n)] = helper(m - 1, n) + helper(m, n - 1)
            return mem[(m, n)]

        return helper(m - 1, n - 1)
