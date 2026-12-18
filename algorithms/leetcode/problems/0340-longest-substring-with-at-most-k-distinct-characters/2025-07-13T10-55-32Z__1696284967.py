class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        res = 0
        seen = Counter()
        start = 0
        encountered_char = 0
        for end in range(len(s)):
            if s[end] not in seen or seen[s[end]] == 0:
                seen[s[end]] = 1
                encountered_char += 1
            else:
                seen[s[end]] += 1
            while encountered_char > k:
                if seen[s[start]] == 1:
                    seen[s[start]] = 0
                    encountered_char -= 1
                else:
                    seen[s[start]] -= 1
                start += 1
            res = max(res, (end - start + 1))
        return res
