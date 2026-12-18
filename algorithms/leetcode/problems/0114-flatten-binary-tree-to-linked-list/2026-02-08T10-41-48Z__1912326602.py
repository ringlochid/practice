# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

        def insert(item, target):
            item_head = item
            item_tail = item
            while item_tail.right:
                item_tail = item_tail.right
            target_head = target
            target_tail = target.right
            target_head.right = item_head
            item_tail.right = target_tail
            return target_tail

        curr = root

        while curr:
            if not curr.left:
                curr = curr.right
                continue
            insert(curr.left, curr)
            curr.left = None
            curr = curr.right