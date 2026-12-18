class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empties = []

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    empties.append((r, c))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[(r // 3) * 3 + (c // 3)].add(val)

        def get_candidates(r, c):
            box_id = (r // 3) * 3 + (c // 3)
            return {str(n) for n in range(1, 10)} - rows[r] - cols[c] - boxes[box_id]

        def backtrack():
            if not empties:
                return True 

            r, c = min(empties, key=lambda x: len(get_candidates(x[0], x[1])))
            candidates = get_candidates(r, c)
            if not candidates:
                return False

            empties.remove((r, c))
            box_id = (r // 3) * 3 + (c // 3)

            for num in candidates:
                board[r][c] = num
                rows[r].add(num)
                cols[c].add(num)
                boxes[box_id].add(num)

                if backtrack():
                    return True

                # Undo the choice
                board[r][c] = "."
                rows[r].remove(num)
                cols[c].remove(num)
                boxes[box_id].remove(num)

            empties.append((r, c))
            return False

        backtrack()