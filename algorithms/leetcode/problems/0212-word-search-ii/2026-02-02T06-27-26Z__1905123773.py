class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = {}

        # store full word at leaf for speed
        for w in words:
            node = trie
            for ch in w:
                node = node.setdefault(ch, {})
            node["$"] = w

        n, m = len(board), len(board[0])
        res = []
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def dfs(r: int, c: int, parent: dict):
            ch = board[r][c]
            if ch not in parent:
                return

            node = parent[ch]

            # add a word
            word = node.pop("$", None)
            if word is not None:
                res.append(word)

            # visited in-place rather than hasing
            board[r][c] = "#"
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m and board[nr][nc] != "#":
                    dfs(nr, nc, node)
            board[r][c] = ch  # restore

            # Prune dead branch (huge speedup)
            if not node:
                parent.pop(ch)

        for i in range(n):
            for j in range(m):
                dfs(i, j, trie)

        return res
