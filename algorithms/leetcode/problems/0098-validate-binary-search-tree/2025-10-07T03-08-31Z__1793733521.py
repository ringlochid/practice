# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def findmax(node):
            if not node:
                return -math.inf
            if not node.right:
                return node.val
            return findmax(node.right)

        def findmin(node):
            if not node:
                return math.inf
            if not node.left:
                return node.val
            return findmin(node.left)

        def check(node):
            if not node:
                return True
            if check(node.left) and check(node.right):
                leftmax = findmax(node.left)
                rightmin = findmin(node.right)
                if node.val > leftmax and node.val < rightmin:
                    return True
            return False

        return check(root)
