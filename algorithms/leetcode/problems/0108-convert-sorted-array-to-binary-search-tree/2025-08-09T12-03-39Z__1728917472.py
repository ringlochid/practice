# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        mem = {}

        def helper(p1, p2):
            if (p1, p2) in mem:
                return mem[(p1, p2)]
            if p1 > p2:
                return None
            if p1 == p2:
                return TreeNode(val=nums[p1])
            mid = p1 + (p2 - p1) // 2
            midNode = TreeNode(val=nums[mid])
            midNode.left = helper(p1, mid - 1)
            midNode.right = helper(mid + 1, p2)
            mem[(p1, p2)] = midNode
            return mem[(p1, p2)]
        return helper(0, len(nums) - 1)
