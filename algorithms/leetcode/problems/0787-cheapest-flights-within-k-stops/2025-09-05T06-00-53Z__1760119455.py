class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:

        adj = defaultdict(list)
        for s, d, p in flights:
            adj[s].append((d, p))
        dist = [math.inf] * n
        dist[src] = 0
        for _ in range(k + 1):
            new_dist = dist[:]
            for u in range(n):
                if dist[u] == math.inf:
                    continue
                for v, w in adj[u]:
                    if dist[u] + w < new_dist[v]:
                        new_dist[v] = dist[u] + w
            dist = new_dist
        return -1 if dist[dst] == math.inf else dist[dst]
