class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = len(nums)
        if k == 1:
            return

        previ, prevj = -1, -1

        for i in range(k - 1, 0, -1):
            for j in range(i, -1, -1):
                if j <= prevj:
                    continue
                if nums[i] > nums[j]:
                    previ = i
                    prevj = j
        if previ == -1 and prevj == -1:
            nums.reverse()
            return
        nums[previ], nums[prevj] = nums[prevj], nums[previ]
        for i in range(prevj + 1, k):
            for j in range(prevj + 1, k - i + prevj):
                if nums[j] > nums[j + 1]:
                    nums[j + 1], nums[j] = nums[j], nums[j + 1]
        if previ == -1 and prevj == -1:
            nums.reverse()
        return
