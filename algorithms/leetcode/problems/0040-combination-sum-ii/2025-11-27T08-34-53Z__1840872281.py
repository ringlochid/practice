class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        n = len(candidates)
        candidates.sort()
        res = []
        path = []

        def dfs(start, path_sum):
            if path_sum == target:
                res.append(path.copy())
                return
            for i in range(start, n):
                num = candidates[i]
                if path_sum + num > target:
                    break
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                path.append(num)
                dfs(i + 1, path_sum + num)
                path.pop()

        dfs(0, 0)
        return res
