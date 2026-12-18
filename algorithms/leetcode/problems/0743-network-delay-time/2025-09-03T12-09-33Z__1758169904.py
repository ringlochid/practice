import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for src, des, w in times:
            adj[src].append((w, des))
        dis = [0] + [math.inf] * n
        dis[k] = 0
        heap = [(0, k)]
        
        while heap:
            di, curr = heapq.heappop(heap)
            if di > dis[curr]:
                continue
            for w, nei in adj[curr]:
                if di + w < dis[nei]:
                    dis[nei] = di + w
                    heapq.heappush(heap, (dis[nei], nei))
        ans = max(dis[1:])
        return -1 if ans == math.inf else ans