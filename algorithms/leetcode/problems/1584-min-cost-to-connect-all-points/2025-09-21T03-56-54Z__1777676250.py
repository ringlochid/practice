class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def distance(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        res = 0
        heap = []
        visited = [False] * len(points)
        visited[0] = True
        for j in range(1, len(points)):
            heapq.heappush(heap, (distance(points[0], points[j]), 0, j))

        while heap:
            weight, src, des = heapq.heappop(heap)
            if visited[des]:
                continue
            res += weight
            visited[des] = True
            for i in range(len(points)):
                if visited[i]:
                    continue
                heapq.heappush(heap, (distance(points[des], points[i]), 0, i))
        return res
