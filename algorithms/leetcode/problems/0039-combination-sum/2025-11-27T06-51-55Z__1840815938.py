class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        curr = 0
        count = [0] * len(candidates)
        used = [0] * len(candidates)
        visited = set()
        for i in range(len(candidates)):
            count[i] = target // candidates[i]

        def backtracking():
            nonlocal curr
            if curr == target:
                tmp = []
                for i in range(len(candidates)):
                    for _ in range(used[i]):
                        tmp.append(candidates[i])
                if tuple(tmp) in visited:
                    return
                visited.add(tuple(tmp))
                res.append(tmp)
                return
            for i in range(len(candidates)):
                if count[i] > 0:
                    curr += candidates[i]
                    count[i] -= 1
                    used[i] += 1
                    if curr <= target:
                        backtracking()
                    curr -= candidates[i]
                    count[i] += 1
                    used[i] -= 1
            return

        backtracking()
        return res
