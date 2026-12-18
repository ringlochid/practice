class Solution:
    def minimumSemesters(self, n: int, relations: List[List[int]]) -> int:
        res = 0
        indegree = [0 for _ in range(n + 1)]
        adj = defaultdict(list)
        for u, v in relations:
            adj[u].append(v)
            indegree[v] += 1
        q = deque([])
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        while q:
            res += 1
            for _ in range(len(q)):
                curr = q.popleft()
                for v in adj[curr]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
        return -1 if any(n != 0 for n in indegree) else res