class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        res = []
        k = len(words[0])
        num = len(words)
        substringlen = k * num
        coun = Counter(words)
        for i in  range(len(s) - substringlen + 1):
            tmp = []
            ii = i
            for _ in range(num):
                tmp.append(s[ii : ii + k])
                ii = ii + k
            if Counter(tmp) == coun:
                res.append(i)
        return res