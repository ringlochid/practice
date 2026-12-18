class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        indegree = [0 for _ in range(numCourses)]
        adj = defaultdict(list)
        for v, u in prerequisites:
            adj[u].append(v)
            indegree[v] += 1
        q = deque([])
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        while q:
            curr = q.popleft()
            res.append(curr)
            for v in adj[curr]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    q.append(v)
        return [] if len(res) < numCourses else res
        