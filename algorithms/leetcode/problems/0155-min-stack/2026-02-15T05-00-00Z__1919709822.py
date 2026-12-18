class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        top, currmn = self.stack[-1] if len(self.stack) else (-1, math.inf)
        mn = min(currmn, val)
        self.stack.append((val, mn))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        if not self.stack:
            return
        return self.stack[-1][0]

    def getMin(self) -> int:
        if not self.stack:
            return
        return self.stack[-1][1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
