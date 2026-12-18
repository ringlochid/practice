class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: List[str]
    ) -> List[List[str]]:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []
        if beginWord == endWord:
            return [[beginWord]]

        letters = "abcdefghijklmnopqrstuvwxyz"

        def findNeighbors(w: str) -> List[str]:
            res = []
            chars = list(w)
            for i, orig in enumerate(chars):
                oi = ord(orig)
                for c in letters:
                    if c == orig:
                        continue
                    chars[i] = c
                    w2 = "".join(chars)
                    if w2 in wordSet:
                        res.append(w2)
                chars[i] = orig
            return res

        parents = defaultdict(list)
        q = deque([beginWord])
        enqueued = {beginWord}
        found = False

        while q and not found:
            layer_visited = set()
            for _ in range(len(q)):
                w = q.popleft()
                for nb in findNeighbors(w):
                    parents[nb].append(w)
                    if nb not in enqueued:
                        enqueued.add(nb)
                        q.append(nb)
                    if nb == endWord:
                        found = True
                    layer_visited.add(nb)
            for x in layer_visited:
                if x in wordSet:
                    wordSet.remove(x)

        if not found:
            return []
        res, path = [], [endWord]

        def dfs(w: str):
            if w == beginWord:
                res.append(path[::-1])
                return
            for p in parents[w]:
                path.append(p)
                dfs(p)
                path.pop()

        dfs(endWord)
        return res
