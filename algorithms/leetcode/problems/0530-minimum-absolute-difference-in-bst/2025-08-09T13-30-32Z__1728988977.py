class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        self.prev = None
        self.ans = float('inf')

        def inorder(node):
            if not node:
                return
            inorder(node.left)
            if self.prev is not None:
                self.ans = min(self.ans, node.val - self.prev)
                if self.ans == 0:
                    return
            self.prev = node.val
            inorder(node.right)

        inorder(root)
        return 0 if self.ans == float('inf') else self.ans
