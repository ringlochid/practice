class Solution:
    def catMouseGame(self, graph: List[List[int]]) -> int:
        n = len(graph)
        DRAW, MOUSE, CAT = 0, 1, 2

        # color[m][c][t] in {0,1,2}; t: 1=mouse to move, 0=cat to move
        color = [[[0] * 2 for _ in range(n)] for __ in range(n)]
        degree = [[[0] * 2 for _ in range(n)] for __ in range(n)]

        # degrees (how many legal moves from a state)
        for m in range(n):
            for c in range(n):
                degree[m][c][1] = len(graph[m])  # mouse's moves
                degree[m][c][0] = len(graph[c]) - (
                    0 in graph[c]
                )  # cat's moves (skip 0)

        # Precompute parents of each (m,c,t): states that can move into it
        parents = [[[[] for _ in range(2)] for _ in range(n)] for __ in range(n)]
        for m in range(n):
            for c in range(n):
                # If it's mouse's turn in (m,c,1), parents were cat-turn states
                parents[m][c][1] = [(m, pc, 0) for pc in graph[c] if pc != 0]
                # If it's cat's turn in (m,c,0), parents were mouse-turn states
                parents[m][c][0] = [(pm, c, 1) for pm in graph[m]]

        q = deque()

        # Terminal states: mouse at hole → mouse wins (both turns), cat catches mouse → cat wins.
        for c in range(1, n):
            for t in (0, 1):
                if color[0][c][t] == DRAW:
                    color[0][c][t] = MOUSE
                    q.append((0, c, t))
        for i in range(n):
            for t in (0, 1):
                if color[i][i][t] == DRAW:
                    color[i][i][t] = CAT
                    q.append((i, i, t))

        while q:
            m, c, t = q.popleft()
            cur = color[m][c][t]

            for pm, pc, pt in parents[m][c][t]:
                if color[pm][pc][pt] != DRAW:
                    continue

                if cur == MOUSE and pt == 1:
                    # Mouse (parent mover) can move to a mouse-win → parent is mouse-win
                    color[pm][pc][pt] = MOUSE
                    q.append((pm, pc, pt))
                elif cur == CAT and pt == 0:
                    # Cat (parent mover) can move to a cat-win → parent is cat-win
                    color[pm][pc][pt] = CAT
                    q.append((pm, pc, pt))
                else:
                    # Parent mover has one fewer safe option
                    degree[pm][pc][pt] -= 1
                    if degree[pm][pc][pt] == 0:
                        # All moves lead to opponent win → parent is opponent's win
                        color[pm][pc][pt] = CAT if pt == 1 else MOUSE
                        q.append((pm, pc, pt))

        return color[1][2][1]
