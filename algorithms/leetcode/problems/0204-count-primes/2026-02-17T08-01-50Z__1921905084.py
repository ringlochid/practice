class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0
        sqr = int(n ** (1/2)) + 1
        is_prime = [i for i in range(n)]

        for i in range(2, sqr):
            if is_prime[i] == -1:
                continue
            for j in range(i * 2, n, i):
                is_prime[j] = -1

        res = 0

        for i in range(2, n):
            if is_prime[i] == -1:
                continue
            res += 1
        return res
                
                
        