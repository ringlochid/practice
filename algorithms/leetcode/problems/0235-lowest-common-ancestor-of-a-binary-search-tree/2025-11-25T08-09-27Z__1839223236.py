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
        anc_p = {p}
        res = TreeNode(-1)

        def dfs(node, tar, isp):
            nonlocal res
            if not node:
                return False
            if node.val == tar.val:
                if not isp:
                    if tar in anc_p:
                        res = tar
                        return False
                return True
            if dfs(node.right, tar, isp) or dfs(node.left, tar, isp):
                if isp:
                    anc_p.add(node)
                    return True
                else:
                    if node in anc_p:
                        res = node
                        return False
                    return True
            return False

        dfs(root, p, True)
        dfs(root, q, False)

        return res
