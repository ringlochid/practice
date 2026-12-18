class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        flat_matrix = []
        for r in matrix:
            for e in r:
                flat_matrix.append(e)

        n = len(flat_matrix)

        l, r = 0, n - 1

        while l <= r:
            mid = (l + r) // 2
            if flat_matrix[mid] == target:
                return True
            if flat_matrix[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return False
