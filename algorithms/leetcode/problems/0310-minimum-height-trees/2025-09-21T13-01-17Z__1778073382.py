class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n <= 2:
            return list(range(n))

        deg = [0]*n
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v); adj[v].append(u)
            deg[u] += 1; deg[v] += 1

        leaves = deque(i for i in range(n) if deg[i] == 1)
        remaining = n

        while remaining > 2:
            layer = len(leaves)
            remaining -= layer
            for _ in range(layer):
                leaf = leaves.popleft()
                for nei in adj[leaf]:
                    deg[nei] -= 1
                    if deg[nei] == 1:
                        leaves.append(nei)

        return list(leaves)