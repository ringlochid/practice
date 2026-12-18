class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordset = set(wordList)
        if endWord not in wordset:
            return 0
        wordset.add(beginWord)

        def one_off(a, b):
            if len(a) != len(b):
                return False
            diff = 0
            for x, y in zip(a, b):
                if x != y:
                    diff += 1
                    if diff > 1:
                        return False
            return diff == 1

        graph = defaultdict(set)
        ws = list(wordset)
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                if one_off(ws[i], ws[j]):
                    graph[ws[i]].add(ws[j])
                    graph[ws[j]].add(ws[i])

        q = deque([beginWord])
        visited = {beginWord}
        depth = 1
        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                if cur == endWord:
                    return depth
                for nei in graph[cur]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append(nei)
            depth += 1
        return 0
