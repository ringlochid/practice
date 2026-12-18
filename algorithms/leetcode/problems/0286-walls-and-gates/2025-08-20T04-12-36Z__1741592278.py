class Solution:
    def wallsAndGates(self, rooms: List[List[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        gates = []
        for i in range(len(rooms)):
            for j in range(len(rooms[0])):
                if rooms[i][j] == 0:
                    gates.append((i, j))
        queue = deque(gates)
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        visited = set()
        depth = 0

        while queue:
            for _ in range(len(queue)):
                curr, curc = queue.popleft()
                visited.add((curr, curc))
                rooms[curr][curc] = min(rooms[curr][curc], depth)

                for mr, mc in directions:
                    if (curr + mr, curc + mc) in visited:
                        continue
                    if (
                        curr + mr < len(rooms)
                        and curr + mr >= 0
                        and curc + mc < len(rooms[0])
                        and curc + mc >= 0
                        and rooms[curr + mr][curc + mc] != -1
                    ):
                        queue.append((curr + mr, curc + mc))
            depth += 1