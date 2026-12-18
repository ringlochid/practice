class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        n = len(graph)
        res = []

        def dfs(path):
            node = path[-1]
            if node == n - 1:
                res.append(path[:])  # copy the current path
                return
            for neighbor in graph[node]:
                path.append(neighbor)
                dfs(path)
                path.pop()  # backtrack

        dfs([0])
        return res
