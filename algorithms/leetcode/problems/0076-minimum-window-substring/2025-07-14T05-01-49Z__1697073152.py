class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        coun = Counter(t)
        seen = Counter()
        have, need = 0, len(coun)

        res = ""
        min_len = float("inf")
        start = 0

        for end in range(len(s)):
            char = s[end]
            seen[char] += 1

            if char in coun and seen[char] == coun[char]:
                have += 1

            while have == need:
                if end - start + 1 < min_len:
                    res = s[start : end + 1]
                    min_len = end - start + 1

                seen[s[start]] -= 1
                if s[start] in coun and seen[s[start]] < coun[s[start]]:
                    have -= 1
                start += 1

        return res
