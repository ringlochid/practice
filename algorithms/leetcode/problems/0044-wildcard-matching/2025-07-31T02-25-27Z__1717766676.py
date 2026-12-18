class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        if s == "" and p == "":
            return True
        if p == "":
            return False
        if all([k == "*" for k in list(p)]):
            return True
        mem = {}

        def checkmatch(p1, p2):
            if p1 == len(s) and p2 == len(p):
                return True
            if p2 == len(p):
                return False
            if p1 == len(s):
                while p2 < len(p):
                    if p[p2] != "*":
                        return False
                    p2 += 1
                return True
            if p2 == len(p):
                return False
            if (p1, p2) in mem:
                return mem[(p1, p2)]
            if p[p2] == "*":
                if checkmatch(p1 + 1, p2) or checkmatch(p1 + 1, p2 + 1) or checkmatch(p1, p2 + 1):
                    return True
            if p[p2] == "?" or s[p1] == p[p2]:
                if checkmatch (p1 + 1, p2 + 1):
                    return True
            mem[(p1, p2)] = False
            return mem[(p1, p2)]

        return checkmatch(0, 0)