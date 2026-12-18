class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = Counter()
        max_freq = 0
        start = 0
        res = 0

        for end in range(len(s)):
            count[s[end]] += 1
            max_freq = max(max_freq, count[s[end]])

            while (end - start + 1) - max_freq > k:
                count[s[start]] -= 1
                start += 1

            res = max(res, end - start + 1)

        return res
