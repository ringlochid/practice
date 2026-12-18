# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        dummy = ListNode()
        dummy.next = head
        curr = head
        tail = curr
        leng = 0
        while curr:
            tail = curr
            leng += 1
            curr = curr.next
        curr = head
        prev = dummy
        for _ in range(leng):
            if curr.val >= x and tail != curr:
                tmpnext = curr.next
                curr.next = None
                tail.next = curr
                tail = tail.next
                prev.next = tmpnext
                curr = tmpnext
            else:
                prev = prev.next
                curr = curr.next
        return dummy.next