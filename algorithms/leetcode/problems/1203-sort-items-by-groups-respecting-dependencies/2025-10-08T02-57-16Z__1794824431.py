class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:

        gid = m
        for i in range(n):
            if group[i] == -1:
                group[i] = gid
                gid += 1
        G = gid

        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj = [[] for _ in range(G)]
        group_indeg = [0] * G

        for v in range(n):
            for u in beforeItems[v]:
                item_adj[u].append(v)
                item_indeg[v] += 1
                gu, gv = group[u], group[v]
                if gu != gv:
                    group_adj[gu].append(gv)
                    group_indeg[gv] += 1

        def topo(adj, indeg):
            q = deque([i for i, d in enumerate(indeg) if d == 0])
            order = []
            while q:
                x = q.popleft()
                order.append(x)
                for y in adj[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        q.append(y)
            return order if len(order) == len(adj) else []

        group_order = topo(group_adj, group_indeg[:])
        if not group_order:
            return []

        items_in_group = [[] for _ in range(G)]
        for i in range(n):
            items_in_group[group[i]].append(i)

        item_order = topo(item_adj, item_indeg[:])
        if not item_order:
            return []

        pos = {x: i for i, x in enumerate(item_order)}
        res = []
        for g in group_order:
            res.extend(sorted(items_in_group[g], key=lambda x: pos[x]))

        return res if len(res) == n else []
