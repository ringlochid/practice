class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for c1, c2 in prerequisites:
            adj[c1].append(c2)
        stackrec = [False] * numCourses
        visited = [False] * numCourses

        def isvalid(node):
            if stackrec[node]:
                return False
            if visited[node]:
                return True
            stackrec[node] = True
            visited[node] = True

            for pre in adj[node]:
                if not isvalid(pre):
                    return False
            stackrec[node] = False
            return True
            
        for c in range(numCourses):
            if not isvalid(c):
                return False
        return True