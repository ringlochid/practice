class Solution:
    def shortestPalindrome(self, s: str) -> str:
        BASE = 31
        MODULI = 1 << 63

        best_position = -1
        hash_forward, hash_backward = 0, 0
        power = 1

        def letter_to_ord(c):
            return ord(c) - 96

        for i in range(len(s)):
            x = letter_to_ord(s[i])

            hash_forward = ((hash_forward + x) * BASE) % MODULI

            power = (power * BASE) % MODULI
            hash_backward = (hash_backward + x * power) % MODULI

            if hash_forward == hash_backward:
                best_position = i

        if best_position == len(s) - 1:
            return s
        return s[best_position + 1:][::-1] + s
