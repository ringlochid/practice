class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        res = []
        nodes = set()
        adj = defaultdict(list)
        outdeg = defaultdict(int)
        indeg = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            nodes.add(u)
            outdeg[u] += 1
            indeg[v] += 1

        start = pairs[0][0]

        for u in nodes:
            if outdeg[u] - indeg[u] == 1:
                start = u

        def dfs(curr):
            while adj[curr]:
                nei = adj[curr].pop()
                dfs(nei)
                res.append([curr, nei])
            return

        dfs(start)
        res.reverse()
        return res
