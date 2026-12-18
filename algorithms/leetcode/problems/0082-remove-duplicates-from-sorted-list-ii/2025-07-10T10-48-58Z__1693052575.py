# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        dummy = ListNode()
        dummy.next = head
        curr = head
        prev = dummy
        while curr and curr.next:
            if curr.val == curr.next.val:
                tmpval = curr.val
                while curr and curr.val == tmpval:
                    prev.next = curr.next
                    curr = curr.next
            else:
                curr = curr.next
                prev = prev.next
        return dummy.next