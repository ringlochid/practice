class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        mem = {}

        def check(p1, p2):
            if p1 == len(s) and p2 == len(p):
                return True
            if p1 > len(s) or p2 >= len(p):
                return False
            if p1 == len(s):
                if p2 + 1 < len(p) and p[p2 + 1] == "*":
                    if check(p1, p2 + 2):
                        return True
                    else:
                        return False
                else:
                    return False
            if p2 + 1 < len(p) and p[p2 + 1] == "*":
                if (p1, p2) in mem:
                    return mem[(p1, p2)]
                if p[p2] == "." or s[p1] == p[p2]:
                    if check(p1, p2 + 2) or check(p1 + 1, p2):
                        return True
                else:
                    if check(p1, p2 + 2):
                        return True
                mem[(p1, p2)] = False
            else:
                if p[p2] == "." or s[p1] == p[p2]:
                    if check(p1 + 1, p2 + 1):
                        return True
            return False

        return check(0, 0)
