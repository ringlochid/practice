# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        mp = {t.val: t for t in trees}

        leaf_vals = set()
        for t in trees:
            if t.left:
                leaf_vals.add(t.left.val)
            if t.right:
                leaf_vals.add(t.right.val)

        root = None
        for t in trees:
            if t.val not in leaf_vals:
                if root is not None:
                    return None
                root = t
        if root is None:
            return None

        def dfs(node, lo, hi):
            if not node:
                return True
            v = node.val
            if not (lo < v < hi):
                return False

            if node.left is None and node.right is None and v in mp and mp[v] is not node:
                merge_root = mp.pop(v)
                node.left = merge_root.left
                node.right = merge_root.right

            return dfs(node.left, lo, v) and dfs(node.right, v, hi)

        mp.pop(root.val)

        if not dfs(root, float("-inf"), float("inf")):
            return None

        return root if not mp else None