class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dp = [10**9 for _ in range(n + 1)]
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))

        dp[0] = 0
        dp[k] = 0
        for _ in range(n):
            nxt = copy.deepcopy(dp)
            for curr in range(1, len(dp)):
                for nei, wei in adj[curr]:
                    nxt[nei] = min(nxt[nei], dp[curr] + wei)
            dp = copy.deepcopy(nxt)
        return -1 if max(dp[1:]) == 10**9 else max(dp[1:])
