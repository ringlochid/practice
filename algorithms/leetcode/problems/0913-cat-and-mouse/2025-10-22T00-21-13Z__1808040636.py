class Solution:
    def catMouseGame(self, graph: List[List[int]]) -> int:
        k_no = len(graph)
        indegree = {}
        labeled_state = defaultdict(int)
        queue = deque([])

        for m_p in range(k_no):
            for c_p in range(k_no):
                for t in range(2):
                    if t:
                        indegree[(m_p, c_p, t)] = len(graph[m_p])
                    else:
                        indegree[(m_p, c_p, t)] = len(graph[c_p]) - (0 in graph[c_p])

        for pos in range(1, k_no):
            for t in (0, 1):
                labeled_state[(0, pos, t)] = 1
                queue.append((0, pos, t))
        for pos in range(k_no):
            for t in (0, 1):
                labeled_state[(pos, pos, t)] = 2
                queue.append((pos, pos, t))

        while queue:
            c_mp, c_cp, c_ist = queue.popleft()
            neighbours = graph[c_cp] if c_ist else graph[c_mp]
            for nei in neighbours:
                if c_ist and nei == 0:
                    continue
                adj_st = (nei, c_cp, 1) if not c_ist else (c_mp, nei, 0)
                if labeled_state[adj_st] != 0:
                    continue
                if c_ist:
                    if labeled_state[(c_mp, c_cp, c_ist)] == 1:
                        indegree[adj_st] -= 1
                        if indegree[adj_st] == 0:
                            labeled_state[adj_st] = 1
                            queue.append(adj_st)
                    else:
                        labeled_state[adj_st] = 2
                        queue.append(adj_st)
                else:
                    if labeled_state[(c_mp, c_cp, c_ist)] == 1:
                        labeled_state[adj_st] = 1
                        queue.append(adj_st)
                    else:
                        indegree[adj_st] -= 1
                        if indegree[adj_st] == 0:
                            labeled_state[adj_st] = 2
                            queue.append(adj_st)

        return labeled_state[(1, 2, 1)]
