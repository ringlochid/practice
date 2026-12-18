# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def merge(lis1, lis2):
            dummy = ListNode()
            prev = dummy
            p1 = lis1
            p2 = lis2
            while p1 and p2:
                if p1.val < p2.val:
                    prev.next = p1
                    p1 = p1.next
                else:
                    prev.next = p2
                    p2 = p2.next
                prev = prev.next

            while p1:
                prev.next = p1
                p1 = p1.next
                prev = prev.next

            while p2:
                prev.next = p2
                p2 = p2.next
                prev = prev.next

            return dummy.next

        def mergesort(lis):
            if not lis or not lis.next:
                return lis
            slow = lis
            fast = lis
            prev = None
            while fast and fast.next:
                prev = slow
                fast = fast.next.next
                slow = slow.next

            prev.next = None
            left = mergesort(lis)
            right = mergesort(slow)

            return merge(left, right)

        return mergesort(head)