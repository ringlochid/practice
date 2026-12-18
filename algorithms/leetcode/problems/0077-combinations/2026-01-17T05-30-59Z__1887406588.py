class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        curr = []

        def backtracking(low, high):
            if len(curr) == k:
                res.append(curr.copy())
                return
            for i in range(low, high):
                if high - i < k - len(curr):
                    return
                curr.append(i + 1)
                backtracking(i + 1, high)
                curr.pop()
            return
        backtracking(0, n)
        return res
