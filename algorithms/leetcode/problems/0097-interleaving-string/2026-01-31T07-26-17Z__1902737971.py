class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1, n2, n3 = len(s1), len(s2), len(s3)
        if n3 != n1 + n2:
            return False

        DP = [[False for _ in range(n2 + 1)] for _ in range(n1 + 1)]

        for i in range(n1 + 1):
            for j in range(n2 + 1):
                if i == j == 0:
                    DP[i][j] = True
                    continue
                p1, p2 = i - 1, j - 1
                if p1 >= 0 and s1[p1] == s3[p1 + p2 + 1]:
                    DP[i][j] = DP[i][j] or DP[i - 1][j]
                if p2 >= 0 and s2[p2] == s3[p1 + p2 + 1]:
                    DP[i][j] = DP[i][j] or DP[i][j - 1]
        return DP[n1][n2]
