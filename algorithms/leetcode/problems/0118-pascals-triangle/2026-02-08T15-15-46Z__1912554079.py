class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = []
        for i in range(numRows):
            n = i + 1
            if n == 1:
                res.append([1])
                continue
            if n == 2:
                res.append([1, 1])
                continue
            curr = [1]
            for j in range(n - 2):
                curr.append(res[-1][j] + res[-1][j + 1])
            curr.append(1)
            res.append(curr)
        return res