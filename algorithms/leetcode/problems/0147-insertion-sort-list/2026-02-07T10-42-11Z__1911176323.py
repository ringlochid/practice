# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def insert(prev, node):
            nxt = prev.next
            prev.next = node
            node.next = nxt

        dummy = ListNode(-math.inf, head)
        dummy.next = head

        curr = head
        prev = dummy

        sorted_len = 1

        while curr:
            idx = 0
            ins_node = dummy
            while idx < sorted_len and ins_node.next and ins_node.next.val <= curr.val:
                ins_node = ins_node.next
                idx += 1
            node = curr
            nxt = curr.next
            if idx >= sorted_len:
                curr = nxt
                prev = prev.next
                sorted_len += 1
                continue
            prev.next = nxt
            insert(ins_node, node)
            curr = nxt
            sorted_len += 1

        return dummy.next