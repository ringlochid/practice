class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        res = len(s)
        for i in range(len(s)):
            if s[i] == " ":
                if (i + 1) <= (len(s) - 1) and s[i + 1] != " ":
                    res = len(s) - i - 1
                else:
                    res -= 1
        return res
