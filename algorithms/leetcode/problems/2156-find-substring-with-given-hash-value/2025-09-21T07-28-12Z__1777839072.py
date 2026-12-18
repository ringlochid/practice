class Solution:
    def subStrHash(self, s: str, power: int, modulo: int, k: int, hashValue: int) -> str:
        n = len(s)
        p_k = pow(power, k, modulo)

        def val(ch: str) -> int:
            return ord(ch) - 96

        h = 0
        ans_idx = 0

        for i in range(n - 1, -1, -1):
            h = (h * power + val(s[i])) % modulo
            if i + k < n:
                h = (h - val(s[i + k]) * p_k) % modulo
            if h == hashValue:
                ans_idx = i

        return s[ans_idx:ans_idx + k]
