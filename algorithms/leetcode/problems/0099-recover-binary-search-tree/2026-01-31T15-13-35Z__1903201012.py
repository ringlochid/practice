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

        def morris_inorder_nodes(root):
            cur = root
            while cur:
                if cur.left is None:
                    yield cur
                    cur = cur.right
                else:
                    pre = cur.left
                    while pre.right and pre.right is not cur:
                        pre = pre.right

                    if pre.right is None:
                        pre.right = cur
                        cur = cur.left
                    else:
                        pre.right = None
                        yield cur
                        cur = cur.right

        first = second = None
        prev = None

        for node in morris_inorder_nodes(root):
            if prev and prev.val > node.val:
                if first is None:
                    first = prev
                second = node
            prev = node

        first.val, second.val = second.val, first.val
