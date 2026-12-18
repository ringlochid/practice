class Solution:
    def longestValidParentheses(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        dp = [0] * n
        stack = []

        for i in range(n):
            if s[i] == "(":
                if i > 0 and s[i - 1] == ")":
                    dp[i] = dp[i - 1]
                stack.append(i)
            else:
                if stack and s[stack[-1]] == "(":
                    dp[stack[-1]] += i - stack[-1] + 1
                    dp[i] = dp[stack[-1]]
                    stack.pop()
                else:
                    stack.append(i)
        return max(dp)
