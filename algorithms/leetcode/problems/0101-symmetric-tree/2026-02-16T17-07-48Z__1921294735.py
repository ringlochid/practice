# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def dfs(le, ri):
            if not le and not ri:
                return True
            if not le or not ri:
                return False
            if le.val != ri.val:
                return False
            return dfs(le.left, ri.right) and dfs(le.right, ri.left)
        return dfs(root.left, root.right)
