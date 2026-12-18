# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        max_cache = {}
        min_cache = {}

        def findmax(node):
            if node in max_cache:
                return max_cache[node]
            if not node.right:
                max_cache[node] = node.val
            else:
                max_cache[node] = findmax(node.right)
            return max_cache[node]

        def findmin(node):
            if node in min_cache:
                return min_cache[node]
            if not node.left:
                min_cache[node] = node.val
            else:
                min_cache[node] = findmin(node.left)
            return min_cache[node]

        def dfs(node):
            if not node:
                return math.inf
            leftdis = math.inf if not node.left else node.val - findmax(node.left)
            rightdis = math.inf if not node.right else findmin(node.right) - node.val
            return min(leftdis, rightdis, dfs(node.left), dfs(node.right))

        return dfs(root)
