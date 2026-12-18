# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:
        visited = []
        tmp = []
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            visited.append(node)
            dfs(node.right)
        dfs(root)
        while visited[-1].val > p.val:
            tmp.append(visited.pop())
        return None if not tmp else tmp[-1]
