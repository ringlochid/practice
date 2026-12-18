class Solution:
    def crackSafe(self, n: int, k: int) -> str:
        res = []
        alph = [str(i) for i in range(k)]
        visited = set()

        def dfs(curr):
            for nei in alph:
                nxt = curr + nei
                if nxt in visited:
                    continue
                visited.add(nxt)
                dfs(nxt[1:])
                res.append(nei)
            return

        dfs("0" * (n - 1))
        return "".join(res[::]) + "0" * (n - 1)
