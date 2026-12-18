class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        child_adj = [[] for _ in range(n)]

        visited = [False] * n
        visited[0] = True

        def construct_tree(node: int) -> None:
            for nei in adj[node]:
                if visited[nei]:
                    continue
                visited[nei] = True
                child_adj[node].append(nei)
                construct_tree(nei)

        construct_tree(0)
        child_info = [[] for _ in range(n)]

        def dfs(node: int):
            num = 0
            dis = 0
            for chi in child_adj[node]:
                child_dis, child_nums = dfs(chi)
                tmp_num = child_nums + 1
                tmp_dis = child_dis + tmp_num
                child_info[node].append((chi, tmp_dis, tmp_num))
                num += tmp_num
                dis += tmp_dis
            return dis, num

        dfs(0)

        res = [0] * n

        def compute_dis(curr: int, prevdis: int, prevnum: int) -> None:
            children = child_info[curr]

            sumup_dis = sum(info[1] for info in children)
            sumup_num = sum(info[2] for info in children)

            nxtdis = prevdis + prevnum
            res[curr] = nxtdis + sumup_dis

            for c_id, c_dis, c_num in children:
                compute_dis(
                    c_id,
                    sumup_dis - c_dis + nxtdis,
                    sumup_num - c_num + prevnum + 1,
                )

        compute_dis(0, 0, 0)
        return res
