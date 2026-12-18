class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            valele = [True] * 10
            for j in range(9):
                if board[i][j] != ".":
                    if valele[int(board[i][j])]:
                        valele[int(board[i][j])] = False
                    else:
                        return False
        for i in range(9):
            valele = [True] * 10
            for j in range(9):
                if board[j][i] != '.':
                    num = int(board[j][i])
                    if valele[num]:
                        valele[num] = False
                    else:
                        return False
        for i in range(3):
            for j in range(3):
                valele = [True] * 10
                for ii in range(3):
                    for jj in range(3):
                        r = 3 * i + ii
                        c = 3 * j + jj
                        if board[r][c] != ".":
                            if valele[int(board[r][c])]:
                                valele[int(board[r][c])] = False
                            else:
                                return False
        return True