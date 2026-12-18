class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        def indexToCoord(idx):
            return (idx // n, idx % n)

        l, r = 0, m * n - 1

        while l <= r:
            mid = (l + r) // 2
            mr, mc = indexToCoord(mid)
            if matrix[mr][mc] == target:
                return True
            if matrix[mr][mc] < target:
                l = mid + 1
            else:
                r = mid - 1
        return False
