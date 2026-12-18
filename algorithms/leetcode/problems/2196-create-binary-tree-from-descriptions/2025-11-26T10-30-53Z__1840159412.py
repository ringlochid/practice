# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:
        keys = set()
        indegree = defaultdict(int)
        adj = defaultdict(list)

        for p, c, isleft in descriptions:
            keys.add(p)
            keys.add(c)
            adj[p].append((c, isleft))
            indegree[c] += 1

        def dfs(key):
            curr = TreeNode(val=key)
            for chi, isleft in adj[key]:
                if isleft:
                    curr.left = dfs(chi)
                else:
                    curr.right = dfs(chi)
            return curr

        key = -1

        for k in keys:
            if indegree[k] == 0:
                key = k
                break

        return dfs(key)
