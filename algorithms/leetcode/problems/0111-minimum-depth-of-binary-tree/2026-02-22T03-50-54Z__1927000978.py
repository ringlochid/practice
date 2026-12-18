# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        q = deque([root])
        depth = 1

        while q:
            for _ in range(len(q)):
                curr = q.popleft()
                if not curr:
                    continue
                if not curr.left and not curr.right:
                    return depth
                q.append(curr.left)
                q.append(curr.right)
            depth += 1
        return depth
