class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        if rowIndex == 0:
            return [1]
        if rowIndex == 1:
            return [1, 1]
        prev = self.getRow(rowIndex - 1)
        tmp = []
        for i in range(rowIndex - 1):
            tmp.append(prev[i] + prev[i + 1])
        return [1] + tmp + [1]