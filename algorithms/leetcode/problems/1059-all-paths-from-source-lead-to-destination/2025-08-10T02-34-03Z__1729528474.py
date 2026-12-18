class Solution:
    def leadsToDestination(
        self, n: int, edges: List[List[int]], source: int, destination: int
    ) -> bool:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
        stack = [False] * n
        good = [False] * n

        def dfs(node):
            if not adj[node]:
                return node == destination
            if good[node]:
                return True
            if stack[node] == True:
                return False
            stack[node] = True
            for nei in adj[node]:
                if not dfs(nei):
                    return False
            stack[node] = False
            good[node] = True
            return True

        return dfs(source)
