class Solution:
    def numDecodings(self, s: str) -> int:

        omni_digit = "*"
        digits_leading = set(["1", "2"])
        digits_following_two = set(str(i) for i in range(7))
        moduli = 10**9 + 7

        def digits_to_possiblility(digits):
            k = len(digits)
            if k > 2 or k < 0:
                return 0
            if digits[0] == "0":
                return 0
            if k == 1:
                return 1 if digits[0] != omni_digit else 9
            if digits[0] != omni_digit and digits[0] not in digits_leading:
                return 0
            if digits[0] == "1":
                return 1 if digits[1] != omni_digit else 9
            if digits[0] == "2":
                if digits[1] == omni_digit:
                    return len(digits_following_two) - 1
                if digits[1] not in digits_following_two:
                    return 0
                return 1
            if digits[1] == omni_digit:
                return 9 + len(digits_following_two) - 1
            if digits[1] not in digits_following_two:
                return 1
            return 2

        n = len(s)

        @cache
        def dfs(k):
            if k == n:
                return 1
            if s[k] == "0":
                return 0
            if k == n - 1:
                return digits_to_possiblility(s[k : k + 1])
            a = digits_to_possiblility(s[k : k + 1])
            b = digits_to_possiblility(s[k : k + 2])
            return (a * dfs(k + 1) + b * dfs(k + 2)) % moduli

        return dfs(0) % moduli
