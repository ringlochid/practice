class Solution:
    def collectTheCoins(self, coins: List[int], edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        n = 0

        for u, v in edges:
            n = max(n, u, v)
            adj[u].append(v)
            adj[v].append(u)
        n += 1
        degree = [len(adj[u]) for u in range(n)]
        visited = [False] * n
        visited_cnt = 0
        q = deque([])
        leaf = deque([])

        for i in range(n):
            if degree[i] == 1:
                visited[i] = True
                if coins[i] == 0:
                    q.append(i)
                else:
                    leaf.append(i)

        while q:
            curr = q.popleft()
            visited_cnt += 1
            for nei in adj[curr]:
                if visited[nei]:
                    continue
                degree[nei] -= 1
                if degree[nei] == 1:
                    visited[nei] = True
                    if coins[nei] == 1:
                        leaf.append(nei)
                    else:
                        q.append(nei)

        for _ in range(2):
            for _ in range(len(leaf)):
                curr = leaf.popleft()
                visited_cnt += 1
                for nei in adj[curr]:
                    if visited[nei]:
                        continue
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        visited[nei] = True
                        leaf.append(nei)

        return max(0, 2 * (n - visited_cnt - 1))
