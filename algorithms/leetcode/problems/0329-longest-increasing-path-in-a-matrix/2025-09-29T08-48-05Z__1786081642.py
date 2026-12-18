class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        outdegree = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
        directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
        m = len(matrix)
        n = len(matrix[0])
        for i in range(m):
            for j in range(n):
                for mr, mc in directions:
                    if i + mr >= 0 and i + mr < m and j + mc >= 0 and j + mc < n:
                        if matrix[i][j] < matrix[i + mr][j + mc]:
                            outdegree[i][j] += 1

        q = deque([])
        for i in range(m):
            for j in range(n):
                if outdegree[i][j] == 0:
                    q.append((i, j))

        res = 0
        while q:
            res += 1
            for _ in range(len(q)):
                currr, currc = q.popleft()
                for mr, mc in directions:
                    if (
                        currr + mr >= 0
                        and currr + mr < m
                        and currc + mc >= 0
                        and currc + mc < n
                    ):
                        if matrix[currr][currc] > matrix[currr + mr][currc + mc]:
                            outdegree[currr + mr][currc + mc] -= 1
                            if outdegree[currr + mr][currc + mc] == 0:
                                q.append((currr + mr, currc + mc))

        return res
