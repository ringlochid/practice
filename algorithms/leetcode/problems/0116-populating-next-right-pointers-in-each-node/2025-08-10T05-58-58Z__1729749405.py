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
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return root
        
        queue = deque([root])
        
        while queue:
            prev = queue.popleft()
            levellen = len(queue)
            if prev.left is not None:
                queue.append(prev.left)
                queue.append(prev.right)
            
            for _ in range(levellen):
                curr = queue.popleft()
                prev.next = curr
                prev = curr
                if prev.left is not None:
                    queue.append(prev.left)
                    queue.append(prev.right)
            prev.next = None
        return root
                
        