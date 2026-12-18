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

        curr_node, prev_node = root, None

        while curr_node:
            if not curr_node.left:
                if prev and prev.val > curr_node.val:
                    if not swap_i:
                        swap_i = prev
                    swap_j = curr_node
                prev = curr_node
                curr_node = curr_node.right
            else:
                prev_node = curr_node.left
                while prev_node.right and prev_node.right is not curr_node:
                    prev_node = prev_node.right

                if prev_node.right is None:
                    prev_node.right = curr_node
                    curr_node = curr_node.left
                else:
                    prev_node.right = None
                    if prev and prev.val > curr_node.val:
                        if not swap_i:
                            swap_i = prev
                        swap_j = curr_node
                    prev = curr_node
                    curr_node = curr_node.right

        swap_i.val, swap_j.val = swap_j.val, swap_i.val
