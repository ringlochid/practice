# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        curr_sum = 0
        curr = []
        res = []

        if not root:
            return res

        def backtracking(node):
            nonlocal curr_sum
            curr_sum += node.val
            curr.append(node.val)
            if not node.left and not node.right:
                if curr_sum == targetSum:
                    res.append(curr.copy())
            if node.left:
                backtracking(node.left)
            if node.right:
                backtracking(node.right)
            curr_sum -= node.val
            curr.pop()
            return
        backtracking(root)
        return res