class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        check_rows = defaultdict(set)
        check_cols = defaultdict(set)
        check_subs = defaultdict(set)

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                num = int(board[i][j])
                if (
                    num in check_rows[i]
                    or num in check_cols[j]
                    or num in check_subs[(i // 3, j // 3)]
                ):
                    return False
                check_rows[i].add(num)
                check_cols[j].add(num)
                check_subs[(i // 3, j // 3)].add(num)
        return True
