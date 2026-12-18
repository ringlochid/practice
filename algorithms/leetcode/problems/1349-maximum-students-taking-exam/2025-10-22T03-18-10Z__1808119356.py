class Solution:
    def maxStudents(self, seats: List[List[str]]) -> int:

        def checkrow(currseats, opt, n):
            if opt == 0:
                return True
            if currseats & opt != 0:
                return False
            if n < 2:
                return True
            if not opt & (opt << 1) == 0:
                return False
            return True

        m = len(seats)
        n = len(seats[0])
        dp = [[-math.inf] * (1 << n) for _ in range(m + 1)]
        for prev in range((1 << n)):
            dp[m][prev] = 0

        for r in range(m - 1, -1, -1):
            currseats = 0
            for s in seats[r]:
                currseats <<= 1
                currseats += 0 if s == "." else 1
            for opt in range((1 << n)):
                if not checkrow(currseats, opt, n):
                    continue
                dp[r][opt] = -math.inf
                for prev in range((1 << n)):
                    if (opt << 1) & prev == 0 and (opt >> 1) & prev == 0:
                        dp[r][opt] = max(dp[r + 1][prev] + opt.bit_count(), dp[r][opt])
        return max(dp[0])
