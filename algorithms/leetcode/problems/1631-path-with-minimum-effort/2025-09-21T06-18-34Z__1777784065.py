class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        n = len(heights)
        m = len(heights[0])
        directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
        heap = []
        heapq.heappush(heap, (0, 0, 0))
        dist = [[math.inf] * m for _ in range(n)]
        dist[0][0] = 0

        while heap:
            weight, r, c = heapq.heappop(heap)
            if r == n - 1 and c == m - 1:
                return weight
            if weight > dist[r][c]:
                continue
            for mr, mc in directions:
                if r + mr >= 0 and r + mr < n and c + mc >= 0 and c + mc < m:
                    tmp = max(
                        abs(heights[r][c] - heights[r + mr][c + mc]),
                        dist[r][c],
                    )
                    if tmp < dist[r + mr][c + mc]:
                        dist[r + mr][c + mc] = tmp
                        heapq.heappush(heap, (tmp, r + mr, c + mc))
        return dist[n - 1][m - 1]
