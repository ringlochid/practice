# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: Optional[TreeNode]) -> List[List[int]]:
        levels = []

        def dfs(node, curr_depth):
            if not node:
                return
            if curr_depth >= len(levels):
                levels.append([node.val])
            else:
                levels[curr_depth].append(node.val)
            dfs(node.left, curr_depth + 1)
            dfs(node.right, curr_depth + 1)
            return
        dfs(root, 0)
        return levels[::-1]
