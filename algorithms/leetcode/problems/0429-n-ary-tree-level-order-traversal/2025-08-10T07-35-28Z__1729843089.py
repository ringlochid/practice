class Solution:
    def levelOrder(self, root: "Node") -> List[List[int]]:
        if not root:
            return []
        res: List[List[int]] = []
        q = deque([root])

        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                q.extend(node.children or [])
            res.append(level)
        return res