# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return None

        val_to_idx = {}
        pre_i = 0
        for i, v in enumerate(inorder):
            val_to_idx[v] = i

        def constructbinarytree(p1, p2):
            nonlocal pre_i
            if p1 > p2 or pre_i >= len(preorder):
                return None
            root_val = preorder[pre_i]
            pre_i += 1
            root = TreeNode(root_val)

            mid = val_to_idx[root_val]
            root.left = constructbinarytree(p1, mid - 1)
            root.right = constructbinarytree(mid + 1, p2)
            return root

        return constructbinarytree(0, len(inorder) - 1)
