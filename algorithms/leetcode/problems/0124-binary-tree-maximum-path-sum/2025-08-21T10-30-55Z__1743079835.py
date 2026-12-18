# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float(-math.inf)
        mem = {}

        def helper(node):
            nonlocal res
            if not node:
                return 0
            if node in mem:
                return mem[node]
            left = max(helper(node.left), 0)
            right = max(helper(node.right), 0)

            res = max(res, node.val + left + right)
            mem[node] = max(node.val + left, node.val + right)
            return mem[node]

        helper(root)
        return res
