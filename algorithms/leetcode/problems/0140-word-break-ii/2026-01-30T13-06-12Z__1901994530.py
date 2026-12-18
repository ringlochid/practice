class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        trie = {}

        def insert_words(word):
            node = trie
            for i in range(len(word)):
                node = node.setdefault(word[i], {})
            node["_end"] = True

        for word in wordDict:
            insert_words(word)

        res = []
        curr = []
        n = len(s)

        def backtracking(p):
            if p == n:
                res.append(" ".join(curr))
            node = trie
            for i in range(p, n):
                if s[i] not in node:
                    return False
                node = node[s[i]]
                if "_end" in node:
                    curr.append(s[p : i + 1])
                    backtracking(i + 1)
                    curr.pop()
            return False

        backtracking(0)
        return res
