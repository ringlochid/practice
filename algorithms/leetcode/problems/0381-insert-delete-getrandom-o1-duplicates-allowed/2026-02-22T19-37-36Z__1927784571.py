import random

class RandomizedCollection:

    def __init__(self):
        self.collection = []
        self.pos = defaultdict(list)

    def _idx_checker(self, val):
        stack = self.pos[val]
        if not stack:
            return
        curr = self.pos[val][-1]
        while not (0 <= curr < len(self.collection)) or self.collection[curr] != val:
            stack.pop()
            if not stack:
                return
            curr = self.pos[val][-1]

    def insert(self, val: int) -> bool:
        self._idx_checker(val)
        is_not_ex = False
        if not self.pos[val]:
            is_not_ex = True
        self.pos[val].append(len(self.collection))
        self.collection.append(val)
        return is_not_ex

    def remove(self, val: int) -> bool:
        self._idx_checker(val)
        if not self.pos[val]:
            return False
        rm_i = self.pos[val].pop()
        last = self.collection[-1]
        self.collection[rm_i] = self.collection[-1]
        self.pos[last].append(rm_i)
        self.collection.pop()
        return True

    def getRandom(self) -> int:
        return random.choice(self.collection)


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()