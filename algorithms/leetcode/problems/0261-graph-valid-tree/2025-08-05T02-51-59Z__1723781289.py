class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if edges == []:
            return True if n == 1 else False
        adj = defaultdict(list)

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        for i in range(n):
            if i not in adj or adj[i] == []:
                return False

        visited = [False] * n
        stack = [False] * n

        def dfs(prev, node):
            if stack[node] == True:
                return False
            if visited[node] == True:
                return True
            stack[node] = True
            visited[node] = True
            for nei in adj[node]:
                if nei == prev:
                    continue
                if not dfs(node, nei):
                    return False
            stack[node] = False
            return True
            
        return True if dfs(-1, 0) and all(visited) else False
            
            
            