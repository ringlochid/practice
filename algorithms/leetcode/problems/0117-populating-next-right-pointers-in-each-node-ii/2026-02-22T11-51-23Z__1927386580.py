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
        @cache
        def comp_dep(node):
            if not node:
                return 0
            return 1 + max(comp_dep(node.left), comp_dep(node.right))

        nxt = None
        def link_a_level(node, curr_dep, depth):
            nonlocal nxt
            if not node:
                return
            if curr_dep == depth:
                node.next = nxt
                nxt = node
                return
            link_a_level(node.right, curr_dep + 1, depth)
            link_a_level(node.left, curr_dep + 1, depth)

        mx_dep = comp_dep(root)
        for d in range(1, mx_dep + 1):
            nxt = None
            link_a_level(root, 0, d)
        return root