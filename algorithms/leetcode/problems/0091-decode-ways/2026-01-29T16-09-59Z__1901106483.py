class Solution:
    def numDecodings(self, s: str) -> int:
        digits_leading = set(["1", "2"])
        digits_following_two = set([str(i) for i in range(7)])
        n = len(s)
        mem = {}

        def dfs(p):
            if p in mem:
                return mem[p]
            if p >= n:
                mem[p] = 1
                return 1
            if s[p] == "0":
                mem[p] = 0
                return 0
            if p == n - 1:
                mem[p] = 1
                return 1
            if s[p] not in digits_leading:
                mem[p] = dfs(p + 1)
                return mem[p]
            if s[p] == "2" and s[p + 1] not in digits_following_two:
                mem[p] = dfs(p + 1)
                return mem[p]
            mem[p] = dfs(p + 2) + dfs(p + 1)
            return mem[p]

        return dfs(0)
