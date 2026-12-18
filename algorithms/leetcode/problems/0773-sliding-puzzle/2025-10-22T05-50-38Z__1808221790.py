class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:

        neibour_idx = {
            0: [1, 3],
            1: [0, 2, 4],
            2: [1, 5],
            3: [0, 4],
            4: [1, 3, 5],
            5: [2, 4],
        }

        def sliding(currstate):
            n1 = list(currstate)
            zero_idx = n1.index(0)
            for i in neibour_idx[zero_idx]:
                n1[zero_idx], n1[i] = n1[i], n1[zero_idx]
                yield tuple(n1)
                n1[i], n1[zero_idx] = n1[zero_idx], n1[i]

        target = (1, 2, 3, 4, 5, 0)
        start = tuple(item for row in board for item in row)
        front = {start}
        back = {target}
        visited = {start, target}
        depth = 0

        while front and back:
            if len(front) > len(back):
                front, back = back, front
            dummy = set()
            for state in front:
                if state in back:
                    return depth
                for nxt in sliding(state):
                    if nxt in back:
                        return depth + 1
                    if nxt in visited:
                        continue
                    visited.add(nxt)
                    dummy.add(nxt)
            front.clear()
            front |= dummy
            depth += 1

        return -1
