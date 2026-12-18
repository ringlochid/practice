class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        is_palindrome = [[False for _ in range(n)] for _ in range(n)]
        for r in range(n):
            for l in range(r + 1):
                if s[l] == s[r] and (r - l < 2 or is_palindrome[l+1][r-1]):
                    is_palindrome[l][r] = True
        DP = [math.inf for _ in range(n)]
        DP[0] = 0
        for i in range(1, n):
            if is_palindrome[0][i]:
                DP[i] = 0
                continue
            for j in range(1, i + 1):
                if is_palindrome[j][i]:
                    DP[i] = min(DP[i], 1 + DP[j-1])
        return DP[n-1]
                