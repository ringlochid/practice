"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Node') -> 'Node':
        def dfs(prev_level):
            head = None
            prev_node = None
            while prev_level:
                if prev_level.left:
                    if not head:
                        head = prev_level.left
                        prev_node = prev_level.left
                    else:
                        prev_node.next = prev_level.left
                        prev_node = prev_level.left
                if prev_level.right:
                    if not head:
                        head = prev_level.right
                        prev_node = prev_level.right
                    else:
                        prev_node.next = prev_level.right
                        prev_node = prev_level.right
                prev_level = prev_level.next
            if not head:
                return
            dfs(head)

        dfs(root)
        return root