from typing import List


class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        dp = [0] * n
        sz = [1] * n
        ans = [0] * n

        def dfs1(u: int, parent: int) -> None:
            for v in adj[u]:
                if v == parent:
                    continue
                dfs1(v, u)
                sz[u] += sz[v]
                dp[u] += dp[v] + sz[v]

        dfs1(0, -1)
        ans[0] = dp[0]

        def dfs2(u: int, parent: int) -> None:
            for v in adj[u]:
                if v == parent:
                    continue
                ans[v] = ans[u] + n - 2 * sz[v]
                dfs2(v, u)

        dfs2(0, -1)
        return ans
