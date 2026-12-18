class Solution:
    def maxSubgraphScore(
        self, n: int, edges: List[List[int]], good: List[int]
    ) -> List[int]:
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        child_score = [-1 if not good[i] else 1 for i in range(n)]
        total_score = [0 for _ in range(n)]

        def dfs1(curr, prev):
            for nei in adj[curr]:
                if nei == prev:
                    continue
                child_score[curr] += max(0, dfs1(nei, curr))
            return child_score[curr]

        def dfs2(curr, prev):
            for nei in adj[curr]:
                if nei == prev:
                    continue
                total_score[nei] = child_score[nei] + max(
                    0, total_score[curr] - max(0, child_score[nei])
                )
                dfs2(nei, curr)

        dfs1(0, -1)
        total_score[0] = child_score[0]
        dfs2(0, -1)

        return total_score
