class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if strs == []:
            return ""
        res = ""
        for i in range(len(strs[0])):
            tmp = strs[0][i]
            for s in strs:
                if len(s) - 1 < i or s[i] != tmp:
                    return res
            res += tmp
        return res
