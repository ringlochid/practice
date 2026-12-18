# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        @cache
        def dfs(node, acc):
            if not node:
                return 0
            if not node.right and not node.left:
                return acc * 10 + node.val
            nxt = acc * 10 + node.val
            return dfs(node.left, nxt) + dfs(node.right, nxt)

        return dfs(root, 0)
            