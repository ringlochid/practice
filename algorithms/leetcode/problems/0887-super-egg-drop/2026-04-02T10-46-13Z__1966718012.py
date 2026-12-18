class Solution:
    def superEggDrop(self, k: int, n: int) -> int:
        DP = [0 for i in range(k + 1)]

        for i in range(1, n + 1):
            nxt = DP.copy()

            for j in range(1, k + 1):
                nxt[j] = DP[j] + DP[j - 1] + 1

                if nxt[j] >= n:
                    return i

            DP = nxt.copy()

        return n
