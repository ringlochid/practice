class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]
        n = len(a)

        @lru_cache(None)
        def dp(l: int, r: int) -> int:
            if r - l <= 1:
                return 0

            best = 0
            al, ar = a[l], a[r]
            for k in range(l + 1, r):
                best = max(best, dp(l, k) + dp(k, r) + al * a[k] * ar)
            return best

        return dp(0, n - 1)
