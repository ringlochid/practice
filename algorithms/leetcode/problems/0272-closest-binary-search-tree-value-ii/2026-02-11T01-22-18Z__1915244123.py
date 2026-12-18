# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestKValues(self, root: Optional[TreeNode], target: float, k: int) -> List[int]:
        lt = []
        ge = []
        def inorder(node):
            if not node:
                return 
            inorder(node.left)
            curr = node.val
            if curr < target:
                lt.append(curr)
            else:
                ge.append(curr)
            inorder(node.right)

        inorder(root)
        nlt = len(lt)
        nge = len(ge)
        p1, p2 = nlt - 1, 0
        idx = 0
        res = []

        while p1 >= 0 and p2 < nge and idx < k:
            diff_lt = target - lt[p1]
            diff_ge = ge[p2] - target
            if diff_lt < diff_ge:
                res.append(lt[p1])
                p1 -= 1
            else:
                res.append(ge[p2])
                p2 += 1
            idx += 1
        while p1 >= 0 and idx < k:
            res.append(lt[p1])
            p1 -= 1
            idx += 1
        while p2 < nge and idx < k:
            res.append(ge[p2])
            p2 += 1
            idx += 1
        return res