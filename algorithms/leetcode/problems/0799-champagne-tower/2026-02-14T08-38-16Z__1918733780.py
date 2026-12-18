class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        if query_row == 0:
            return 1.0 if poured >= 1 else poured
        curr, prev = [0.0] * (query_row + 1), [0.0] * (query_row + 1)
        prev[0] += poured

        for i in range(1, query_row + 1):
            curr = [0.0] * (query_row + 1)
            for j in range(i + 1):
                if j - 1 >= 0:
                    curr[j] += max(0, (prev[j - 1] - 1) / 2)
                if j < i:
                    curr[j] += max(0, (prev[j] - 1) / 2)
            prev = curr.copy()
        return curr[query_glass] if curr[query_glass] < 1.0 else 1.0
