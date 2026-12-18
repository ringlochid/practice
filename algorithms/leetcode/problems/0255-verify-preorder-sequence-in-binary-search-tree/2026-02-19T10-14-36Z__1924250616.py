class Solution:
    def verifyPreorder(self, preorder: List[int]) -> bool:
        idx = 0
        def dfs(low, high):
            nonlocal idx
            if idx == len(preorder):
                return
            curr = preorder[idx]
            if curr > high or curr < low:
                return
            idx += 1
            dfs(low, curr - 1)
            dfs(curr + 1, high)
            return
        dfs(0, math.inf)
        return idx == len(preorder)