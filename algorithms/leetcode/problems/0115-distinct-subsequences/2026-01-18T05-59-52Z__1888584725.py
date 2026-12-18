class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n = len(s)
        m = len(t)
        if m > n:
            return 0
        mem = {}

        def dfs(p1, p2):
            if (p1, p2) in mem:
                return mem[(p1, p2)]
            if p2 == m:
                mem[(p1, p2)] = 1
                return mem[(p1, p2)]
            if p1 == n or p1 >= (n + p2 -m + 1):
                mem[(p1, p2)] = 0
                return mem[(p1, p2)]
            res = 0
            for i in range(p1, n + p2 - m + 1):
                if s[i] != t[p2]:
                    continue
                res += dfs(i + 1, p2 + 1)
            mem[(p1, p2)] = res
            return mem[(p1, p2)]
        return dfs(0, 0)
        