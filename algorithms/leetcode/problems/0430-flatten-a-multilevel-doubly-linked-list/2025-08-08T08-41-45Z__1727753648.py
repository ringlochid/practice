"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(-1, None, None, None)
        dummy.next = head

        def flat(curr):
            if not curr:
                return None
            if not curr.next:
                if curr.child is not None:
                    headofchild = curr.child
                    curr.child = None
                    curr.next = headofchild
                    headofchild.prev = curr
                    return flat(headofchild)
                else:
                    return curr
            last = curr
            while curr.next:
                if curr.child is not None:
                    nextnode = curr.next
                    headofchild = curr.child
                    curr.child = None
                    curr.next = headofchild
                    headofchild.prev = curr
                    tail = flat(headofchild)
                    tail.next = nextnode
                    nextnode.prev = tail
                    curr = tail
                    last = curr
                else:
                    curr = curr.next
                    last = curr
            return last
        flat(head)
        return dummy.next