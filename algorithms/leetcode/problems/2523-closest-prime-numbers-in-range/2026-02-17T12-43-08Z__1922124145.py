class Solution:
    def closestPrimes(self, left: int, right: int) -> List[int]:
        n = right + 1
        if n <= 2:
            return [-1, -1]
        sqr = int(n ** (1/2)) + 1
        is_prime = [i for i in range(n)]

        for i in range(2, sqr):
            if is_prime[i] == -1:
                continue
            for j in range(i * 2, n, i):
                is_prime[j] = -1

        prime = [i for i in range(2, n) if (left <= i <= right and is_prime[i] != -1)]

        if len(prime) < 2:
            return [-1, -1]

        mn_dis = math.inf
        k = len(prime)
        res = [-1, -1]

        for i in range(k - 1):
            if prime[i + 1] - prime[i] < mn_dis:
                mn_dis = prime[i + 1] - prime[i]
                res = [prime[i], prime[i + 1]]
        return res