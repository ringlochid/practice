class Solution:
    def hasPath(
        self, maze: List[List[int]], start: List[int], destination: List[int]
    ) -> bool:
        visited = set()
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        def trypath(r, c, d):
            if r == destination[0] and c == destination[1]:
                return True
            visited.add((r, c, d))
            for i in range(len(directions)):
                mr, mc = directions[i]
                ismoved = False
                rolledr = r
                rolledc = c
                while (
                    mr + rolledr < len(maze)
                    and mr + rolledr >= 0
                    and mc + rolledc < len(maze[0])
                    and mc + rolledc >= 0
                    and maze[mr + rolledr][mc + rolledc] != 1
                ):
                    ismoved = True
                    rolledr = mr + rolledr
                    rolledc = mc + rolledc
                if ismoved and (rolledr, rolledc, i) not in visited:
                    if trypath(rolledr, rolledc, i):
                        return True
            return False

        sr, sc = start
        return trypath(sr, sc, -1)
