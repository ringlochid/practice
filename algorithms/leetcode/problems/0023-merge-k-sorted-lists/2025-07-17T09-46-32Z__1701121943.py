# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def merge(h1, h2):
            dummy = ListNode()
            curr = dummy
            while h1 and h2:
                if h1.val < h2.val:
                    curr.next = h1
                    h1 = h1.next
                else:
                    curr.next = h2
                    h2 = h2.next
                curr = curr.next
            while h1:
                curr.next = h1
                h1 = h1.next
                curr = curr.next
            while h2:
                curr.next = h2
                h2 = h2.next
                curr = curr.next
            return dummy.next

        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]
        return merge(
            self.mergeKLists(lists[0 : len(lists) // 2]),
            self.mergeKLists(lists[len(lists) // 2 : len(lists)]),
        )
