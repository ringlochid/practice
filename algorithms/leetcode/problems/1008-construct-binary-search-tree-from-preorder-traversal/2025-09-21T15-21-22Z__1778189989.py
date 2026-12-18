# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: List[int]) -> Optional[TreeNode]:
        def builder(p1, p2):
            if p1 > p2:
                return None
            root = TreeNode(preorder[p1])
            mid = p2
            for i in range(p1 + 1, p2 + 1):
                if preorder[i] > preorder[p1]:
                    mid = i - 1
                    break
            root.left = builder(p1 + 1, mid)
            root.right = builder(mid + 1, p2)
            return root
        return builder(0, len(preorder) - 1)
