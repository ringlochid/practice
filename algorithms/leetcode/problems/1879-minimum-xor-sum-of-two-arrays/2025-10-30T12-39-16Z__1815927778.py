class Solution:
    def minimumXORSum(self, nums1: List[int], nums2: List[int]) -> int:
        # Hamiltonion path problem
        def cost(p1, p2):
            return nums1[p1] ^ nums2[p2]

        n = len(nums1)
        mask_size = 1 << n
        INF = 10 ** 15
        dp = [[INF for _ in range(n)] for _ in range(mask_size)]

        for i in range(n):
            dp[1 << i][i] = cost(0, i)
            dp[0][i] = 0

        for mask in range(1, mask_size):
            for i in range(n):
                if (1 << i) & mask != (1 << i):
                    continue
                pmask = (1 << i) ^ mask
                for j in range(n):
                    if (1 << j) & pmask == (1 << j):
                        dp[mask][i] = min(
                            dp[mask][i], dp[pmask][j] + cost(pmask.bit_count(), i)
                        )
        return min(dp[(1 << n) - 1])
