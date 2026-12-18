class Solution:
    def longestValidParentheses(self, s: str) -> int:
        n = len(s)
        dp = [0] * n
        st = []
        best = 0
        for i, ch in enumerate(s):
            if ch == "(":
                st.append(i)
            elif st:
                j = st.pop()
                L = i - j + 1
                dp[i] = L + (dp[j - 1] if j > 0 else 0)
                best = max(best, dp[i])
        return best
