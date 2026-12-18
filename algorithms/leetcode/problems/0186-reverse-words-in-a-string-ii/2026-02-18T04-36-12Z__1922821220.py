class Solution:
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def reverseArr(l, r):
            assert l <= r
            while l < r:
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1

        n = len(s)

        reverseArr(0, n - 1)

        le = 0

        for ri in range(n - 1):
            if s[ri] == ' ':
                reverseArr(le, ri - 1)
                le = ri + 1

        reverseArr(le, n - 1)