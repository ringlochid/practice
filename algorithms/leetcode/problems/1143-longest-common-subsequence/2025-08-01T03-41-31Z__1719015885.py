class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        mem = {}
        def helper(p1, p2):
            if p1 == len(text1) or p2 ==  len(text2):
                return 0
            if (p1, p2) in mem:
                return mem[(p1, p2)]
            if text1[p1] == text2[p2]:
                mem[(p1, p2)] = 1 + helper(p1 + 1, p2 + 1)
            else:
                mem[(p1, p2)] = max(helper(p1 + 1, p2), helper(p1, p2 + 1))
            return mem[(p1, p2)]
        return helper(0, 0)
        