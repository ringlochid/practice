class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        prev = [float(poured)]
        for r in range(query_row):
            curr = [0.0] * (r + 2)
            for c in range(r + 1):
                overflow = max(0.0, (prev[c] - 1.0) / 2.0)
                curr[c] += overflow
                curr[c + 1] += overflow
            prev = curr
        return min(1.0, prev[query_glass])
