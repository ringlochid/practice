class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        seen = set()
        n = len(s)

        for l in range(n - k + 1):
            r = l + k
            if s[l:r] not in seen:
                seen.add(s[l:r])
        return len(seen) == (1 << k)
