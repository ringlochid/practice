# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        visited = set()

        def helper(node):
            if not node:
                return False
            if node.val in visited:
                return True
            target = k - node.val
            visited.add(target)
            if target > node.val:
                if helper(node.right):
                    return True
                if helper(node.left):
                    return True
            else:
                if helper(node.left):
                    return True
                if helper(node.right):
                    return True
            return False

        return helper(root)
