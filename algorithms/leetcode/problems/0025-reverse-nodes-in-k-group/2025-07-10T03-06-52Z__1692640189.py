# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or k <= 1:
            return head
        curr = head
        leng = 1
        while curr.next is not None:
            curr = curr.next
            leng += 1

        numgr = leng // k
        dummy = ListNode()
        dummy.next = head
        curr = head
        prev = dummy
        for _ in range(numgr):
            reverse = None
            tail = curr
            for _ in range(k):
                tmpnext = curr.next
                curr.next = reverse
                reverse = curr
                curr = tmpnext
            prev.next = reverse
            tail.next = curr
            prev = tail
        return dummy.next