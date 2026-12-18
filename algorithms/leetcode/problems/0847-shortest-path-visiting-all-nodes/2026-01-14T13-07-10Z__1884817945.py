class Solution:
    def shortestPathLength(self, graph: List[List[int]]) -> int:
        n = len(graph)
        full = (1 << n) - 1

        q = deque([])
        dist = [[math.inf] * (1 << n) for _ in range(n)]

        for i in range(n):
            m = 1 << i
            q.append((i, m))
            dist[i][m] = 0

        while q:
            curr, mask = q.popleft()
            d = dist[curr][mask]
            if mask == full:
                return d
            for nei in graph[curr]:
                nmask = mask | (1 << nei)
                if dist[nei][nmask] == math.inf:
                    dist[nei][nmask] = d + 1
                    q.append((nei, nmask))
        return math.inf
