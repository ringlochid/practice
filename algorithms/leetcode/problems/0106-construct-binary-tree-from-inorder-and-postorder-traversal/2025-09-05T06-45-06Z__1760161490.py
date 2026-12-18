# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        inorder_idx = {v: i for i, v in enumerate(inorder)}
        post_idx = len(postorder) - 1

        def builder(p1, p2):
            nonlocal post_idx
            if p1 > p2 or post_idx < 0:
                return None
            root = TreeNode(postorder[post_idx])
            post_idx -= 1

            mid = inorder_idx[root.val]

            root.right = builder(mid + 1, p2)
            root.left = builder(p1, mid - 1)
            return root
        return builder(0, len(inorder) - 1)
