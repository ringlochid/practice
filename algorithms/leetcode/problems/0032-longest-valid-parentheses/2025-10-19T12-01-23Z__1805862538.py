class Solution:
    def longestValidParentheses(self, s: str) -> int:
        best = left = right = 0
        for ch in s:
            left += ch == "("
            right += ch == ")"
            if left == right:
                best = max(best, 2 * right)
            elif right > left:
                left = right = 0
        left = right = 0
        for ch in reversed(s):
            left += ch == "("
            right += ch == ")"
            if left == right:
                best = max(best, 2 * left)
            elif left > right:
                left = right = 0
        return best
