class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        MODULI = 10 ** 9 + 7

        prev_dp = [0] * (k + 2)
        curr_dp = [0] * (k + 2)

        prev_dp[1] = 1

        for i in range(n - 1, 0, -1):
            for j in range(1, min(k + 1, n - i + 2)):
                curr_dp[j] = (prev_dp[j - 1] + (n - i) * prev_dp[j]) % MODULI
            prev_dp = curr_dp.copy()
        return curr_dp[k]    
            