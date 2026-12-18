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
        def dfs(root, p, q):
            if not root:
                return root
            if p.val == root.val or q.val == root.val:
                return root
            if p.val > root.val:
                if q.val < root.val:
                    return root
                return dfs(root.right, p, q)
            else:
                if q.val > root.val:
                    return root
                return dfs(root.left, p, q)

        return dfs(root, p, q)
