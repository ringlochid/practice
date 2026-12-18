class TwoSum:

    def __init__(self):
        self.mapper = defaultdict(int)

    def add(self, number: int) -> None:
        self.mapper[number] += 1

    def find(self, value: int) -> bool:
        ctrl = self.mapper
        for num in ctrl:
            if value - num in ctrl and (value - num != num or ctrl[num] > 1):
                return True
        return False


# Your TwoSum object will be instantiated and called as such:
# obj = TwoSum()
# obj.add(number)
# param_2 = obj.find(value)
