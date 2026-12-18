# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        def findmax(node):
            if not node.right:
                return node.val
            return findmax(node.right)

        def findmin(node):
            if not node.left:
                return node.val
            return findmin(node.left)

        def dfs(node):
            if not node:
                return math.inf
            leftdis = math.inf if not node.left else node.val - findmax(node.left)
            rightdis = math.inf if not node.right else findmin(node.right) - node.val
            return min(leftdis, rightdis, dfs(node.left), dfs(node.right))

        return dfs(root)
