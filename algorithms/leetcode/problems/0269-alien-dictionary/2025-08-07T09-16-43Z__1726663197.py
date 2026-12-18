class Solution:
    def alienOrder(self, words: List[str]) -> str:
        adj = defaultdict(set)
        all_chars = set()

        for word in words:
            for char in word:
                all_chars.add(char)

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))
            if w1[:min_len] == w2[:min_len] and len(w1) > len(w2):
                return ""
            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visited = {}
        result = []
        visiting = set()

        def dfs(c):
            if c in visiting:
                return False
            if c in visited:
                return True
            visiting.add(c)
            for nei in adj[c]:
                if not dfs(nei):
                    return False
            visiting.remove(c)
            visited[c] = True
            result.append(c)
            return True

        for c in all_chars:
            if c not in visited:
                if not dfs(c):
                    return ""

        return "".join(reversed(result))
