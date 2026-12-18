class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        mem = {}

        def check(p1, p2):
            if (p1, p2) in mem:
                return mem[(p1, p2)]

            if p2 == len(p):
                return p1 == len(s)

            match = p1 < len(s) and (s[p1] == p[p2] or p[p2] == '.')
            if p2 + 1 < len(p) and p[p2 + 1] == "*":
                mem[(p1, p2)] = (check(p1, p2 + 2) or (match and check(p1 + 1, p2)))
                return mem[(p1, p2)]
            else:
                mem[(p1, p2)] = (match and check(p1 + 1, p2 + 1))
                return mem[(p1, p2)]
            return False

        return check(0, 0)
