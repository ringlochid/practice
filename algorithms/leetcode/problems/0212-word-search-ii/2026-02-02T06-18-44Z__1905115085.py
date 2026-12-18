class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = {}

        def insertWord(word):
            curr = trie
            for i in range(len(word)):
                curr = curr.setdefault(word[i], {})
            curr["_end_of_word"] = True

        for w in words:
            insertWord(w)

        visited = set()
        res = set()
        curr = []
        directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
        n = len(board)
        m = len(board[0])

        def backtracking(r, c, node):
            ch = board[r][c]
            if ch not in node:
                return False
            if len(curr) >= 10:
                return False
            curr.append(ch)
            nei = node[ch]
            if "_end_of_word" in nei:
                res.add("".join(curr))
            for mr, mc in directions:
                if not (0 <= mr + r < n) or not (0 <= mc + c < m):
                    continue
                if (mr + r, mc + c) in visited:
                    continue
                visited.add((mr + r, mc + c))
                backtracking(mr + r, mc + c, nei)
                visited.remove((mr + r, mc + c))
            curr.pop()
            return False

        for i in range(n):
            for j in range(m):
                visited.add((i, j))
                backtracking(i, j, trie)
                visited.clear()
        return list(res)
