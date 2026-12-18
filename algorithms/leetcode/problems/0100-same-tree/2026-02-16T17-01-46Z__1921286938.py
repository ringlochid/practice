# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(nodeq, nodep):
            if not nodep and not nodeq:
                return True
            if not nodep or not nodeq:
                return False
            if nodep.val != nodeq.val:
                return False
            if not dfs(nodeq.left, nodep.left):
                return False
            if not dfs(nodeq.right, nodep.right):
                return False
            return True

        return dfs(p, q)
