class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n = len(s1)
        m = len(s2)
        k = len(s3)

        if n + m != k:
            return False

        @cache
        def check(p1, p2, p3, prev):
            if p1 == n and p2 == m and p3 == k:
                return True

            if prev == 1:
                if p2 >= m:
                    return False
                if s3[p3] != s2[p2]:
                    return False
                for i in range(p2, m):
                    curr_p3 = p3 + i - p2
                    if s3[curr_p3] != s2[i]:
                        break
                    if check(p1, i + 1, curr_p3 + 1, 2):
                        return True
                return False

            if p1 >= n:
                return False

            if s3[p3] != s1[p1]:
                return False

            for i in range(p1, n):
                curr_p3 = p3 + i - p1
                if s3[curr_p3] != s1[i]:
                    break
                if check(i + 1, p2, curr_p3 + 1, 1):
                    return True
            return False

        return check(0, 0, 0, 1) or check(0, 0, 0, 2)
