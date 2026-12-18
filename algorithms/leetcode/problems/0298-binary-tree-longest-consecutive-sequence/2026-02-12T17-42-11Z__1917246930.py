# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestConsecutive(self, root: Optional[TreeNode]) -> int:

        def is_consecutive(node1, node2):
            if not node1 or not node2:
                return False
            return node2.val - node1.val == 1
            
        def dfs(node):
            if not node:
                return (0, 0)
            if not node.left and not node.right:
                return (1, 1)
            left_pref, left_best = dfs(node.left)
            right_pref, right_best = dfs(node.right)
            prefix = 1
            if is_consecutive(node, node.left):
                prefix = max(prefix, 1 + left_pref)
            if is_consecutive(node, node.right):
                prefix = max(prefix, 1 + right_pref)
            best = max(max(left_best, right_best), prefix)
            return (prefix, best)

        _, res = dfs(root)
        return res