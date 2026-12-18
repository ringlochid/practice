class WordDictionary:

    def __init__(self):
        self.child = {}
        self.is_end = False

    def addWord(self, word: str) -> None:
        curr = self
        for c in word:
            nxt = curr.child.get(c)
            if nxt is None:
                nxt = WordDictionary()
                curr.child[c] = nxt
            curr = nxt
        curr.is_end = True

    def search(self, word: str) -> bool:
        n = len(word)

        @lru_cache()
        def dfs(p, curr):
            if p == n:
                return curr.is_end
            if word[p] != "." and word[p] not in curr.child:
                return False
            if word[p] != ".":
                nxt = curr.child[word[p]]
                return dfs(p + 1, nxt)
            for k in curr.child:
                nxt = curr.child[k]
                if dfs(p + 1, nxt):
                    return True
            return False

        return dfs(0, self)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
