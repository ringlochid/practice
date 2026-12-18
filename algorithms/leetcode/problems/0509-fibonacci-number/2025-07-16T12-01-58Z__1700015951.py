class Solution:
    def fib(self, n: int) -> int:
        cache = {}
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]
        else:
            num = self.fib(n - 1) + self.fib(n - 2)
            cache[num] = num
            return num