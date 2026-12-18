class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = s
        solved = False
        seen = Counter()
        coun = Counter(t)
        start = 0
        for end in range(len(s)):
            seen[s[end]] += 1
            if seen >= coun:
                solved = True
                while s[start] not in coun or seen[s[start]] - 1 >= coun[s[start]]:
                    seen[s[start]] -= 1
                    start += 1
                if len(res) > end - start + 1:
                    res = s[start : end + 1]
        return res if solved else ""
