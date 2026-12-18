# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        if not head:
            return None
        listlen = 1
        root = TreeNode(head.val)
        currtreenode = root
        curr = head.next
        while curr:
            currtreenode.right = TreeNode(curr.val)
            currtreenode = currtreenode.right
            curr = curr.next
            listlen += 1

        def treebalance(root, leng, isright):
            if not root or leng < 2:
                return root
            mid = leng // 2
            if isright:
                for _ in range(mid):
                    T1 = root.right
                    T1.left = root
                    root.right = None
                    root = T1
            else:
                for _ in range(mid):
                    T1 = root.left
                    T1.right = root
                    root.left = None
                    root = T1
            if isright:
                root.left = treebalance(root.left, mid, False)
                root.right = treebalance(root.right, leng - mid - 1, True)
            else:
                root.left = treebalance(root.left, leng - mid - 1, False)
                root.right = treebalance(root.right, mid, True)
            return root
        return treebalance(root, listlen, True)
