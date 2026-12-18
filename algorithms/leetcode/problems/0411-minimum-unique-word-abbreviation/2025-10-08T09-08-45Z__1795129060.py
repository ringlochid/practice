class Solution:
    def minAbbreviation(self, target: str, dictionary: List[str]) -> str:
        shortest = math.inf
        res_list = []
        division = [False] * len(target)
        degree = [0] * len(dictionary)

        for i in range(len(dictionary)):
            if len(dictionary[i]) != len(target):
                degree[i] = math.inf

        pending = set([i for i in range(len(dictionary)) if degree[i] == 0])

        def backtrack(curridx, currminlen):
            nonlocal res_list
            nonlocal shortest
            if not pending:
                if shortest > currminlen:
                    res_list = copy.deepcopy(division)
                    shortest = currminlen
                    return
            if curridx >= len(target):
                return
            division[curridx] = True
            for i in range(len(dictionary)):
                if degree[i] == math.inf:
                    continue
                if dictionary[i][curridx] != target[curridx]:
                    degree[i] += 1
                    if i in pending:
                        pending.remove(i)
            minlen = (
                currminlen + 1
                if curridx == 0 or curridx == len(target) - 1
                else currminlen + 2
            )
            backtrack(curridx + 1, minlen)
            division[curridx] = False
            for i in range(len(dictionary)):
                if degree[i] == math.inf:
                    continue
                if dictionary[i][curridx] != target[curridx]:
                    degree[i] -= 1
                    if degree[i] == 0:
                        pending.add(i)
            backtrack(curridx + 1, currminlen)
            return

        backtrack(0, 1)
        res = ""
        p1 = p2 = 0
        while p2 < len(target):
            if p1 == p2 and res_list[p2]:
                res += str(target[p1])
                p1 += 1
                p2 += 1
            while p2 < len(target) and not res_list[p2]:
                p2 += 1
            if p1 < p2:
                res += str(p2 - p1)
                p1 = p2
        return res
