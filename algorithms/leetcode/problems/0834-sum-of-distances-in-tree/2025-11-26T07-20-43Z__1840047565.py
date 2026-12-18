class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        child_adj = defaultdict(list)

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = {0}

        def construct_tree(node):
            for nei in adj[node]:
                if nei in visited:
                    continue
                child_adj[node].append(nei)
                visited.add(nei)
                construct_tree(nei)
            return

        construct_tree(0)

        child_info = defaultdict(list)

        def dfs(node):
            num = 0
            dis = 0
            for chi in child_adj[node]:
                child_id, child_dis, child_nums = dfs(chi)
                tmp_dis = child_dis + child_nums + 1
                tmp_num = child_nums + 1
                child_info[node].append(
                    (child_id, child_dis + child_nums + 1, child_nums + 1)
                )
                num += tmp_num
                dis += tmp_dis
            return (node, dis, num)

        dfs(0)
        res = [0] * n

        def compute_dis(curr, prevdis, prevnum):
            sumup_dis = sum([i[1] for i in child_info[curr]])
            sumup_num = sum([i[2] for i in child_info[curr]])
            nxtdis = prevdis + prevnum
            res[curr] = nxtdis + sumup_dis
            for c_id, c_dis, c_num in child_info[curr]:
                compute_dis(
                    c_id, sumup_dis - c_dis + nxtdis, sumup_num - c_num + prevnum + 1
                )
            return

        compute_dis(0, 0, 0)
        return res
