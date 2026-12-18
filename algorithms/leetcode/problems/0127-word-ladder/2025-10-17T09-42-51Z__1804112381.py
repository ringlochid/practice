class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        L = len(beginWord)
        words = set(wordList)
        words.add(beginWord)

        buckets = defaultdict(list)
        for w in words:
            for i in range(L):
                buckets[w[:i] + "*" + w[i + 1:]].append(w)

        front = {beginWord}
        back = {endWord}
        visited = {beginWord, endWord}
        depth = 1

        while front and back:
            if len(front) > len(back):
                front, back = back, front

            nxt = set()
            for w in front:
                for i in range(L):
                    pat = w[:i] + "*" + w[i + 1:]
                    for nei in buckets[pat]:
                        if nei in back:
                            return depth + 1
                        if nei not in visited:
                            visited.add(nei)
                            nxt.add(nei)
                    buckets[pat] = []
            front = nxt
            depth += 1

        return 0
