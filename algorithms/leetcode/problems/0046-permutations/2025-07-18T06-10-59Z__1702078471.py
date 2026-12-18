class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        stack = []
        res = []
        visited = [False for _ in range(len(nums))]

        def backtrack():
            if len(stack) == len(nums):
                res.append(stack.copy())
                return
            for i in range(len(nums)):
                if not visited[i]:
                    stack.append(nums[i])
                    visited[i] = True
                    backtrack()

                    stack.pop()
                    visited[i] = False
            return
        backtrack()
        return res
