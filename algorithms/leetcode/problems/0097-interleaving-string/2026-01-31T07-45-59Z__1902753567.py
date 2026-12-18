class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1, n2, n3 = len(s1), len(s2), len(s3)
        if n3 != n1 + n2:
            return False

        DP = [False for _ in range(n2 + 1)]

        for i in range(n1 + 1):
            for j in range(n2 + 1):
                if i == j == 0:
                    DP[j] = True
                    continue
                elif i == 0:
                    DP[j] = DP[j - 1] and s2[j - 1] == s3[i + j - 1]
                elif j == 0:
                    DP[j] = DP[j] and s1[i - 1] == s3[i + j - 1]
                else:
                    DP[j] = (DP[j] and s1[i - 1] == s3[i + j - 1]) or (
                        DP[j - 1] and s2[j - 1] == s3[i + j - 1]
                    )
        return DP[n2]
