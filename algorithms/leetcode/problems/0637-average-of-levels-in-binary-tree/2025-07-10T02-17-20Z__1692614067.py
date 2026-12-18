# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
        level_sum = []
        level_count = []

        def dfs(node, level):
            if not node:
                return
            if level == len(level_sum):
                level_sum.append(node.val)
                level_count.append(1)
            else:
                level_sum[level] += node.val
                level_count[level] += 1

            dfs(node.left, level + 1)
            dfs(node.right, level + 1)

        dfs(root, 0)
        return [s / c for s, c in zip(level_sum, level_count)]