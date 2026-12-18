from sortedcontainers import SortedList


class SummaryRanges:

    def __init__(self):
        self.stream = SortedList()

    def addNum(self, value: int) -> None:
        self.stream.add(value)

    def getIntervals(self) -> List[List[int]]:
        res = []
        l, r = 0, 0
        while l <= r < len(self.stream):
            if r + 1 < len(self.stream) and self.stream[r] + 1 >= self.stream[r + 1]:
                r += 1
            else:
                res.append((self.stream[l], self.stream[r]))
                r += 1
                l = r
        return res


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()
