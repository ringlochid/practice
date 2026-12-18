class Solution:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        def check_prime(n):
            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    return False
            return True

        primes = set()

        for i in range(2, 32):
            if check_prime(i):
                primes.add(i)

        res = 0

        for i in range(left, right + 1):
            if i.bit_count() in primes:
                res += 1

        return res
