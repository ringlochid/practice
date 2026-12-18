class Solution:
    def reverseWords(self, s: str) -> str:
        res = []
        p1 = len(s) - 1
        while p1 >= 0:
            while p1 >= 0 and s[p1] == " ":
                p1 -= 1
            if p1 < 0:
                break
            p2 = p1
            while p1 >= 0 and s[p1] != " ":
                p1 -= 1

            res.append(s[p1 + 1:p2 + 1])
        return " ".join(res)
