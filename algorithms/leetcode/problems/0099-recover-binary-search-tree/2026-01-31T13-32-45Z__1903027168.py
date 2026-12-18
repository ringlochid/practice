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
        swap_i, swap_j = -1, -1
        inorder = []

        def dfs(node):
            if not node:
                return
            dfs(node.left)
            inorder.append(node.val)
            dfs(node.right)

        dfs(root)

        for i in range(len(inorder) - 1, 0, -1):
            if inorder[i] < inorder[i - 1]:
                swap_i = i
                break

        for i in range(len(inorder) - 1):
            if inorder[i] > inorder[i + 1]:
                swap_j = i
                break

        inorder[swap_i], inorder[swap_j] = inorder[swap_j], inorder[swap_i]

        def recover(node):
            if not node:
                return
            recover(node.right)
            node.val = inorder.pop()
            recover(node.left)

        recover(root)
