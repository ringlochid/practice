from typing import List

class Solution:
    def minimumXORSum(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        FULL = (1 << n) - 1
        INF = 10**18

        dp = [INF] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            k = mask.bit_count()
            if k >= n:
                continue
            remaining = FULL ^ mask
            m = remaining
            while m:
                lsb = m & -m
                j = (lsb.bit_length() - 1)
                new_mask = mask | lsb
                dp[new_mask] = min(dp[new_mask], dp[mask] + (nums1[k] ^ nums2[j]))
                m ^= lsb

        return dp[FULL]
