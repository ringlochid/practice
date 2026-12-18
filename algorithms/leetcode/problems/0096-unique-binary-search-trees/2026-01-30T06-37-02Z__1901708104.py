class Solution:
    def numTrees(self, n: int) -> int:
        mem = {}

        def dfs(n):
            if n == 0:
                return 1
            if n == 1:
                return 1
            if n == 2:
                return 2
            if n in mem:
                return mem[n]
            res = 0
            for i in range(n):
                res += dfs(i) * dfs(n - 1 - i)
            mem[n] = res
            return res

        return dfs(n)
