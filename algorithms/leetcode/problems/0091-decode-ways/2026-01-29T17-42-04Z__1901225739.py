class Solution:
    def numDecodings(self, s: str) -> int:
        digits_leading = set(["1", "2"])
        n = len(s)

        DP = [0] * (n + 1)
        if s[0] == "0":
            return 0
        DP[0] = 1
        DP[1] = 1

        for i in range(2, n + 1):
            if s[i - 1] == "0":
                if not 0 < int(s[i - 2 : i]) <= 26:
                    return 0
                DP[i] = DP[i - 2]
                continue
            if s[i - 2] not in digits_leading:
                DP[i] = DP[i - 1]
                continue
            if not 0 < int(s[i - 2 : i]) <= 26:
                DP[i] = DP[i - 1]
                continue
            DP[i] = DP[i - 2] + DP[i - 1]

        return DP[n]
