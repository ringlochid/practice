class Solution:
    def __init__(self):
        self.adjList: Dict[str, List[str]] = {}
        self.currPath: List[str] = []
        self.shortestPaths: List[List[str]] = []

    def findNeighbors(self, word: str, wordSet: Set[str]) -> List[str]:
        res = []
        chars = list(word)
        for i in range(len(chars)):
            orig = chars[i]
            for c in "abcdefghijklmnopqrstuvwxyz":
                if c == orig:
                    continue
                chars[i] = c
                w2 = "".join(chars)
                if w2 in wordSet:
                    res.append(w2)
            chars[i] = orig
        return res

    def backtrack(self, src: str, dst: str):
        if src == dst:
            path = self.currPath.copy()
            path.reverse()
            self.shortestPaths.append(path)
            return
        if src not in self.adjList:
            return
        for p in self.adjList[src]:
            self.currPath.append(p)
            self.backtrack(p, dst)
            self.currPath.pop()

    def bfs(self, beginWord: str, endWord: str, wordSet: Set[str]):
        q = deque([beginWord])
        wordSet.discard(beginWord)
        found = False
        isEnqueued: Set[str] = {beginWord}
        while q and not found:
            visited: Set[str] = set()
            for _ in range(len(q)):
                w = q.popleft()
                for nb in self.findNeighbors(w, wordSet):
                    visited.add(nb)
                    if nb not in self.adjList:
                        self.adjList[nb] = []
                    self.adjList[nb].append(w)
                    if nb not in isEnqueued:
                        q.append(nb)
                        isEnqueued.add(nb)
                    if nb == endWord:
                        found = True
            for x in visited:
                wordSet.discard(x)

    def findLadders(
        self, beginWord: str, endWord: str, wordList: List[str]
    ) -> List[List[str]]:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []
        if beginWord == endWord:
            return [[beginWord]]

        self.adjList.clear()
        self.shortestPaths.clear()
        self.currPath = [endWord]

        self.bfs(beginWord, endWord, wordSet)
        self.backtrack(endWord, beginWord)
        return self.shortestPaths
