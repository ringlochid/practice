class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:

        adj = defaultdict(list)
        for s, d, p in flights:
            adj[s].append((d, p))
        DP = [[math.inf] * n for _ in range(k + 2)]
        DP[0][src] = 0

        for i in range(1, k + 2):
            DP[i] = DP[i - 1][:]
            for j in range(n):
                if DP[i - 1][j] == math.inf:
                    continue
                for des, pri in adj[j]:
                    DP[i][des] = min(DP[i][des], DP[i - 1][j] + pri)
        return -1 if DP[k + 1][dst] == math.inf else DP[k + 1][dst]
