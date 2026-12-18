class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        stack = []
        res = []
        count = Counter(nums)

        def backtrack():
            if len(stack) == len(nums):
                res.append(stack.copy())
                return
            for n in count:
                if count[n] > 0:
                    stack.append(n)
                    count[n] -= 1
                    backtrack()

                    stack.pop()
                    count[n] += 1
            return
        backtrack()
        return res