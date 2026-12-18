class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)

        for i in range(n):
            current = nums[i]

            while 1 <= current <= n and nums[current - 1] != current:
                nums[current - 1], nums[i] = current, nums[current - 1]
                current = nums[i]

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1
