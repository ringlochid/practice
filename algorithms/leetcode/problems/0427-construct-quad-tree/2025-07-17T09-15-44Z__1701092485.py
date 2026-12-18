"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""


class Solution:
    def construct(self, grid: List[List[int]]) -> "Node":
        def helper(r1, r2, c1, c2):
            first = grid[r1][c1]
            same = True
            for i in range(r1, r2):
                for j in range(c1, c2):
                    if grid[i][j] != first:
                        same = False
                        break
                if not same:
                    break

            if same:
                return Node(first == 1, True, None, None, None, None)

            midr = (r1 + r2) // 2
            midc = (c1 + c2) // 2

            return Node(
                False,
                False,
                helper(r1, midr, c1, midc),
                helper(r1, midr, midc, c2),
                helper(midr, r2, c1, midc),
                helper(midr, r2, midc, c2), 
            )

        n = len(grid)
        return helper(0, n, 0, n)
