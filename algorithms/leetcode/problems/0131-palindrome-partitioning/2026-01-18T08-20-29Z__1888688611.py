class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        def check(l, r):
            if l == r:
                return True
            while l < r and s[l] == s[r]:
                l += 1
                r -= 1
            return l >= r

        res = []
        curr = []
        def dfs(p):
            if p >= n:
                res.append(curr.copy())
                return
            for i in range(p, n):
                if not check(p, i):
                    continue
                curr.append(s[p: i+1])
                dfs(i + 1)
                curr.pop()
            return
        dfs(0)
        return res