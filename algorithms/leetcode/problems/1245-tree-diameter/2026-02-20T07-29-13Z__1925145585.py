class Solution:
    def treeDiameter(self, edges: List[List[int]]) -> int:
        if not edges:
            return 0
        n = 0
        adj = defaultdict(list)
        for u, v in edges:
            n = max(n, u, v)
            adj[u].append(v)
            adj[v].append(u)
        n += 1

        degree = [0] * n
        for i in range(n):
            degree[i] = len(adj[i])

        q = deque(i for i in range(n) if degree[i] <= 1)
        remaining = n
        layers = 0

        while remaining > 2:
            sz = len(q)
            remaining -= sz
            for _ in range(sz):
                leaf = q.popleft()
                for nei in adj[leaf]:
                    if degree[nei] == 0:
                        continue
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        q.append(nei)
                degree[leaf] = 0
            layers += 1

        return 2 * layers if remaining == 1 else 2 * layers + 1
