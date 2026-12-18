class Solution:
    def shortestPalindrome(self, s: str) -> str:
        t = "^" + "#" + "#".join(s) + "#" + "$"
        n = len(t)

        max_length = 0
        C, R = 0, 0
        P = [0] * n

        for i in range(n):
            if C < i < R:
                mir = 2 * C - i
                P[i] = min(R - i, P[mir])
            l, r = i - 1 - P[i], i + 1 + P[i]
            while 0 <= l and r < n and t[l] == t[r]:
                if r > R:
                    R = r
                    C = i
                l -= 1
                r += 1
                P[i] += 1
            if i - P[i] == 1:
                max_length = max(max_length, P[i])
        suffix = s[max_length:][::-1]
        return suffix + s
