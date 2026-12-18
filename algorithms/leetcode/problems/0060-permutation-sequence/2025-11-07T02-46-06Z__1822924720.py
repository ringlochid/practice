class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        mem = {}

        def factorial(n):
            if n == 1:
                mem[1] = 1
                return mem[1]
            if n in mem:
                return mem[n]
            mem[n] = n * factorial(n - 1)
            return mem[n]

        factorial(n)
        currlist = [i for i in range(1, n + 1)]
        res = []

        for i in range(n - 1, 0, -1):
            idx = math.ceil(k / mem[i]) - 1
            res.append(currlist[idx])
            currlist.pop(idx)
            k = k % mem[i]
        res.append(currlist[0])
        return "".join([str(n) for n in res])
