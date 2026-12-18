class Solution:
    def shortestDistance(self, grid: List[List[int]]) -> int:
        INF = 0x7fffffff
        n = len(grid)
        m = len(grid[0])
        dir = [(0, -1), (-1, 0), (0, 1), (1, 0)]

        reached_indegree = [[0 for _ in range(m)] for _ in range(n)]
        dist = [[0 for _ in range(m)] for _ in range(n)]
        buildings = set()
        obstacles = set()

        def valid_idx(r, c):
            return (0 <= r < n and 0 <= c < m)
        
        def bfs(r, c):
            q = deque([(r, c)])
            visited = {(r, c)}
            dis = 0
            while q:
                for _ in range(len(q)):
                    curr_r, curr_c = q.popleft()
                    dist[curr_r][curr_c] += dis
                    reached_indegree[curr_r][curr_c] += 1
                    for mr, mc in dir:
                        nei_r = mr + curr_r
                        nei_c = mc + curr_c
                        if not valid_idx(nei_r, nei_c):
                            continue
                        if (nei_r, nei_c) in visited:
                            continue
                        if grid[nei_r][nei_c] == 2 or grid[nei_r][nei_c] == 1:
                            visited.add((nei_r, nei_c))
                            continue
                        visited.add((nei_r, nei_c))
                        q.append((nei_r, nei_c))
                dis += 1

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    buildings.add((i, j))
                    bfs(i, j)
                    dist[i][j] = INF
                elif grid[i][j] == 2:
                    obstacles.add((i, j))
                    dist[i][j] = INF

        best = INF
        for i in range(n):
            for j in range(m):
                if (i, j) in buildings or (i, j) in obstacles:
                    continue
                if reached_indegree[i][j] != len(buildings):
                    continue
                best = min(best, dist[i][j])
        return best if best < INF else -1