# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = math.inf
        iter_no = 1

        def inorder(node):
            nonlocal iter_no
            nonlocal res
            if not node:
                return
            inorder(node.left)
            if iter_no == k:
                res = node.val
            iter_no += 1
            inorder(node.right)
            return

        inorder(root)
        return res
