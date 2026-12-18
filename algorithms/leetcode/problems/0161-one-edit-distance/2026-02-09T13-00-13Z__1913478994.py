class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        p1, p2 = 0, 0

        def proceed(p1, p2):
            while p1 < n and p2 < m and s[p1] == t[p2]:
                p1 += 1
                p2 += 1
            return (p1, p2)

        p1, p2 = proceed(p1, p2)

        if p1 == n and p2 == m:
            return False

        del_p1, del_p2 = p1 + 1, p2
        ins_p1, ins_p2 = p1, p2 + 1
        rep_p1, rep_p2 = p1 + 1, p2 + 1

        del_p1, del_p2 = proceed(del_p1, del_p2)
        ins_p1, ins_p2 = proceed(ins_p1, ins_p2)
        rep_p1, rep_p2 = proceed (rep_p1, rep_p2)
        def valid(p1, p2):
            return p1 == n and p2 == m
        return valid(del_p1, del_p2) or valid(ins_p1, ins_p2) or valid(rep_p1, rep_p2)