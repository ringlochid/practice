class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        res = 0
        fresh = set()
        q = deque([])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    fresh.add((i, j))
                elif grid[i][j] == 2:
                    q.append((i, j))
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        while q:
            if len(fresh) == 0:
                return res
            for _ in range(len(q)):
                nr, nc = q.popleft()

                for mr, mc in directions:
                    if (
                        0 <= mr + nr
                        and mr + nr < len(grid)
                        and 0 <= mc + nc
                        and mc + nc < len(grid[0])
                        and (mr + nr, mc + nc) in fresh
                    ):
                        q.append((mr + nr, mc + nc))
                        fresh.remove((mr + nr, mc + nc))
            res += 1
        return res if len(fresh) == 0 else -1
