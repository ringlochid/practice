from sortedcontainers import SortedList

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.sorted_list = SortedList(-n for n in nums)
        self.k = k

    def add(self, val: int) -> int:
        self.sorted_list.add(-val)
        return -self.sorted_list[self.k - 1]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)