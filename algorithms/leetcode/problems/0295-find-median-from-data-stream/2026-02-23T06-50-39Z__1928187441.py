from sortedcontainers import SortedList

class MedianFinder:

    def __init__(self):
        self.sorted_list = SortedList()

    def addNum(self, num: int) -> None:
        self.sorted_list.add(num)

    def findMedian(self) -> float:
        n = len(self.sorted_list)
        if n == 0:
            raise Exception('no median in empty list')
        if n == 1:
            return self.sorted_list[0]
        if n % 2 == 0:
            return (self.sorted_list[n//2] + self.sorted_list[n//2 - 1]) / 2.0
        return self.sorted_list[n//2]


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()