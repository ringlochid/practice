class Solution:
    def calcEquation(
        self, equations: List[List[str]], values: List[float], queries: List[List[str]]
    ) -> List[float]:
        adj = defaultdict(list)
        res = []

        for (u, v), val in zip(equations, values):
            adj[u].append((v, val))
            adj[v].append((u, 1.0 / val))

        def dfs(src, des, visited):
            if src == des:
                return 1.0
            if not adj[src]:
                return -1.0
            visited.add(src)
            for nei, w in adj[src]:
                if nei in visited:
                    continue
                val = dfs(nei, des, visited)
                if val != -1.0:
                    return w * val
            return -1.0

        res = [0.0] * len(queries)
        for i, (s, d) in enumerate(queries):
            if s not in adj or d not in adj:
                res[i] = -1.0
            else:
                res[i] = dfs(s, d, set())

        return res
