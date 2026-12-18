class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        zerorow = set()
        zerocol = set()
        m = len(matrix)
        n = len(matrix[0])
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zerorow.add(i)
                    zerocol.add(j)
        for r in zerorow:
            matrix[r] = [0 for _ in range(len(matrix[r]))]

        for c in zerocol:
            for i in range(m):
                matrix[i][c] = 0
        return
