# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        swap_i, swap_j = None, None
        prev = None

        def dfs(node):
            nonlocal prev
            nonlocal swap_i
            nonlocal swap_j
            if not node:
                return
            dfs(node.left)
            if prev and prev.val > node.val:
                if not swap_i:
                    swap_i = prev
                swap_j = node
            prev = node
            dfs(node.right)
        
        dfs(root)

        swap_i.val, swap_j.val = swap_j.val, swap_i.val
