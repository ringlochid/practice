class Solution:
    def minimumDeletions(self, s: str) -> int:
        n = len(s)
        DP_A = [0] * n
        DP_B = [0] * n

        for i in range(n):
            if i == 0:
                DP_A[i] = 1 if s[i] == 'a' else 0
                DP_B[i] = 1 if s[i] == 'b' else 0
                continue
            DP_A[i] = DP_A[i - 1] + 1 if s[i] == 'a' else DP_A[i - 1]
            DP_B[i] = DP_B[i - 1] + 1 if s[i] == 'b' else DP_B[i - 1]

        best = min(DP_A[n - 1], DP_B[n - 1])

        for i in range(1, n):
            best = min(best, DP_B[i - 1] + DP_A[n - 1] - DP_A[i])
        return best
        