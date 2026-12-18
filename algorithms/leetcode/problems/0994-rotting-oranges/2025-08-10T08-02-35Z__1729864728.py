class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = set()
        q = deque()

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh.add((r, c))
                elif grid[r][c] == 2:
                    q.append((r, c))

        if not fresh:
            return 0

        dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        minutes = 0

        while q:
            changed = False
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) in fresh:
                        fresh.remove((nr, nc))
                        q.append((nr, nc))
                        changed = True
            if changed:
                minutes += 1
            else:
                break

        return minutes if not fresh else -1
