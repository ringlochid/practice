# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head is None or head.next is None:
            return None
        dummy = ListNode()
        dummy.next = head
        leng = 1
        tail = dummy
        while tail.next is not None:
            tail = tail.next
            leng += 1
        prev = leng - n - 1
        pre = dummy
        for _ in range(prev):
            pre = pre.next
        if pre.next.next is not None:
            pre.next = pre.next.next
        else:
            pre.next = None
        return dummy.next
