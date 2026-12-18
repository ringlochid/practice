class Solution:
    def numSquares(self, n: int) -> int:
        # BFS Solution
        visited = [False] * (n + 1)
        queue = deque([n])
        visited[n] = True
        depth = 0

        while queue:
            for _ in range(len(queue)):
                curr = queue.popleft()
                if curr == 0:
                    return depth
                numrange = int(math.sqrt(curr))
                for k in range(1, numrange + 1):
                    nxt = curr - (k**2)
                    if not visited[nxt]:
                        visited[nxt] = True
                        queue.append(nxt)
            depth += 1
        return math.inf
