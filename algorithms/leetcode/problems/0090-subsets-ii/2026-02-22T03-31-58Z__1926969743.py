class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()

        def backtrack(curr=[], index=0):
            ans.append(curr[:])
            for i in range(index, len(nums)):
                if i != index and nums[i] == nums[i - 1]:
                    continue
                backtrack(curr + [nums[i]], i + 1)

        backtrack()
        return ans
