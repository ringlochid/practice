class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        n = len(graph)
        res = []
        queue = deque([[0]])

        while queue:
            path = queue.popleft()
            if path[-1] == n - 1:
                res.append(path)
                continue
            for nei in graph[path[-1]]:
                queue.append(path + [nei])
        return res
