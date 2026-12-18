class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def backtrack(amo):
            if amo == 0:
                return 0
            if amo < 0:
                return float('inf')
            if amo in memo:
                return memo[amo]

            min_coins = float('inf')
            for c in coins:
                res = backtrack(amo - c)
                if res != float('inf'):
                    min_coins = min(min_coins, 1 + res)

            memo[amo] = min_coins
            return min_coins

        result = backtrack(amount)
        return result if result != float('inf') else -1
