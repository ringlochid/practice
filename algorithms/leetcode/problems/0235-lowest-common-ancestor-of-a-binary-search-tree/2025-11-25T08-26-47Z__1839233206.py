# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Solution:
    def lowestCommonAncestor(
        self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode":
        def dfs(node, p, q):
            if not node:
                return None

            pv, qv, rv = p.val, q.val, node.val

            if pv < rv and qv < rv:
                return dfs(node.left, p, q)

            if pv > rv and qv > rv:
                return dfs(node.right, p, q)

            return node

        return dfs(root, p, q)
