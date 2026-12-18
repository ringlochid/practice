class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        dig = []
        while n != 0:
            dig.append(n % 10)
            n = n // 10
        count = Counter(dig)
        stack = []

        def backtrack():
            if len(stack) == len(dig):
                if stack[0] == 0:
                    return False
                num = 0
                for d in stack:
                    num *= 10
                    num += d
                return num > 0 and (num & (num - 1)) == 0
            for d in count:
                if count[d] > 0:
                    stack.append(d)
                    count[d] -= 1
                    if backtrack():
                        return True
                    stack.pop()
                    count[d] += 1
            return False

        return backtrack()
