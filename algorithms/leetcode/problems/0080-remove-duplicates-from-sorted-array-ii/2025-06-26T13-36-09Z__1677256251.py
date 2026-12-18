class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = len(nums)
        count = 1
        i = 1
        while i < len(nums):
            if nums[i] != nums[i - 1]:
                count = 1
                i += 1
            else:
                count += 1
                if count >= 3:
                    nums.remove(nums[i])
                    k -= 1
                else:
                    i += 1
        return k
