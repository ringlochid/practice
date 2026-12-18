class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        visited = [[False] * n for _ in range(m)]
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def backtrack(row, col, index):
            if index == len(word):
                return True
            if (
                row < 0
                or row >= m
                or col < 0
                or col >= n
                or visited[row][col]
                or board[row][col] != word[index]
            ):
                return False

            visited[row][col] = True
            for dr, dc in directions:
                if backtrack(row + dr, col + dc, index + 1):
                    return True
            visited[row][col] = False
            return False

        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0):
                    return True
        return False
