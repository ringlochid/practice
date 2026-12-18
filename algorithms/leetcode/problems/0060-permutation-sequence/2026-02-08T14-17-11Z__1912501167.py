class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        nums = list(range(1, n + 1))
        factorial = [1] * (n + 1)
        for i in range(1, n + 1):
            factorial[i] = factorial[i - 1] * i

        result = []
        k -= 1

        for i in range(n, 0, -1):
            digit = k // factorial[i - 1]
            result.append(str(nums[digit]))
            nums.pop(digit)

            k %= factorial[i - 1]

        return "".join(result)
