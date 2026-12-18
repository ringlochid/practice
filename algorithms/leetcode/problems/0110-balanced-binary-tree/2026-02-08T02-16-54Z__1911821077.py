# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_valid = True
        @cache
        def check(node):
            nonlocal is_valid
            if not node:
                return 0
            le = 1 + check(node.left)
            ri = 1 + check(node.right)
            if abs(le - ri) > 1:
                is_valid = False
            return max(le, ri)
        check(root)
        return is_valid