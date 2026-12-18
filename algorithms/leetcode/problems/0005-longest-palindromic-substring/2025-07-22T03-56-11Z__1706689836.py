class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        def expand(left, right):
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1:right]

        max_pal = ""
        for i in range(n):
            p1 = expand(i, i)
            p2 = expand(i, i + 1)
            max_pal = max(max_pal, p1, p2, key=len)

        return max_pal
