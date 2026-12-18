class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1:
            return -1
        res = 0
        queue = deque([(0, 0)])
        visited = set()
        directions = [
            (-1, -1),
            (-1, 0),
            (0, -1),
            (1, -1),
            (-1, 1),
            (1, 0),
            (0, 1),
            (1, 1),
        ]
        while queue:
            width = len(queue)
            for _ in range(width):
                node = queue.popleft()
                if node in visited:
                    continue
                visited.add(node)
                if node == (len(grid) - 1, len(grid) - 1):
                    return res + 1
                for mr, mc in directions:
                    if (
                        0 <= node[0] + mr
                        and node[0] + mr < len(grid)
                        and 0 <= node[1] + mc
                        and node[1] + mc < len(grid)
                        and grid[node[0] + mr][node[1] + mc] == 0
                    ):
                        queue.append((node[0] + mr, node[1] + mc))
            res += 1
        return -1
