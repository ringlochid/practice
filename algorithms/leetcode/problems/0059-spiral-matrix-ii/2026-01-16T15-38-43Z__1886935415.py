class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        if n == 1:
            return [[1]]
        l, t, r, b = 0, 0, n-1, n-1
        res = [[0 for _ in range(n)] for _ in range(n)]
        curr = 1

        while r >= l and b >= t:
            j = l
            while j <= r:
                res[t][j] = curr
                curr += 1
                j += 1
            t += 1
            i = t
            while i <= b:
                res[i][r] = curr
                curr += 1
                i += 1
            r -= 1
            j = r
            while j >= l:
                res[b][j] = curr
                curr += 1
                j -= 1
            b -= 1
            i = b
            while i >= t:
                res[i][l] = curr
                curr += 1
                i -= 1
            l += 1

        return res
                