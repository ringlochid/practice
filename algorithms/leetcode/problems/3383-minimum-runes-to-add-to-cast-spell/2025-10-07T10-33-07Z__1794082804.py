class Solution:
    def minRunesToAdd(
        self, n: int, crystals: List[int], flowFrom: List[int], flowTo: List[int]
    ) -> int:
        g = [[] for _ in range(n)]
        for u, v in zip(flowFrom, flowTo):
            g[u].append(v)

        idx = 0
        ids = [-1] * n
        low = [0] * n
        onstack = [False] * n
        st = []
        comp = [-1] * n
        comp_cnt = 0

        def dfs(u: int):
            nonlocal idx, comp_cnt
            ids[u] = low[u] = idx
            idx += 1
            st.append(u)
            onstack[u] = True
            for v in g[u]:
                if ids[v] == -1:
                    dfs(v)
                    low[u] = min(low[u], low[v])
                elif onstack[v]:
                    low[u] = min(low[u], ids[v])
            if low[u] == ids[u]:
                while True:
                    x = st.pop()
                    onstack[x] = False
                    comp[x] = comp_cnt
                    if x == u:
                        break
                comp_cnt += 1

        for i in range(n):
            if ids[i] == -1:
                dfs(i)

        has_crystal = [False] * comp_cnt
        for c in crystals:
            has_crystal[comp[c]] = True

        indeg = [0] * comp_cnt
        for u in range(n):
            cu = comp[u]
            for v in g[u]:
                cv = comp[v]
                if cu != cv:
                    indeg[cv] += 1

        return sum(1 for k in range(comp_cnt) if indeg[k] == 0 and not has_crystal[k])
