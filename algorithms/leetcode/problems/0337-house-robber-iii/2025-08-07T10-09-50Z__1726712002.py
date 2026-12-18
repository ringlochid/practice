# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        mem = {}

        def dfs(node):
            if not node:
                return 0
            if not node.left and not node.right:
                return node.val
            if node in mem:
                return mem[node]
            leftmax = (
                0 if not node.left else (dfs(node.left.left) + dfs(node.left.right))
            )
            rightmax = (
                0 if not node.right else (dfs(node.right.left) + dfs(node.right.right))
            )
            mem[node] = max(node.val + leftmax + rightmax, dfs(node.left) + dfs(node.right))
            return mem[node]

        return dfs(root)
