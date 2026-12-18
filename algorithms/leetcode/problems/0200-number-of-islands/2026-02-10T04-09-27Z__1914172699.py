class UnionFind:
    def __init__(self, n, m):
        self.par = [[(j, i) for i in range(m)] for j in range(n)]
        self.rank = [[0 for _ in range(m)] for _ in range(n)]
        self.method = "quick_union"

    def union(self, id_a, id_b):
        assert len(id_a) == 2
        assert len(id_b) == 2
        root_a = self.find(id_a)
        root_b = self.find(id_b)
        if root_a == root_b:
            return

        if self.rank[root_a[0]][root_a[1]] > self.rank[root_b[0]][root_b[1]]:
            self.par[root_a[0]][root_a[1]] = root_b
        elif self.rank[root_a[0]][root_a[1]] < self.rank[root_b[0]][root_b[1]]:
            self.par[root_b[0]][root_b[1]] = root_a
        else:
            self.par[root_a[0]][root_a[1]] = root_b
            self.rank[root_b[0]][root_b[1]] += 1

    def find(self, id):
        root_r, root_c = id
        while self.par[root_r][root_c] != (root_r, root_c):
            root_r, root_c = self.par[root_r][root_c]

        curr_r, curr_c = id
        while (curr_r, curr_c) != (root_r, root_c):
            next_r, next_c = self.par[curr_r][curr_c]
            self.par[curr_r][curr_c] = (root_r, root_c)
            curr_r, curr_c = next_r, next_c

        return (root_r, root_c)


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        uf = UnionFind(n, m)
        directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]

        visited = set()

        def valid_id(id):
            r, c = id
            return 0 <= r < n and 0 <= c < m

        for i in range(n):
            for j in range(m):
                if grid[i][j] != "1":
                    continue
                for mr, mc in directions:
                    cr, cc = i + mr, j + mc
                    if not valid_id((cr, cc)) or (cr, cc) in visited:
                        continue
                    if grid[cr][cc] != "1":
                        continue
                    uf.union((i, j), (cr, cc))
                visited.add((i, j))

        groups = set()

        for i in range(n):
            for j in range(m):
                if grid[i][j] != "1":
                    continue
                groups.add(uf.find((i, j)))
        return len(groups)
