class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        keys = list(set(candidates))
        count = Counter(candidates)
        n = len(keys)
        stack = []
        res = []

        def dfs(start, rem):
            if start >= n:
                return
            if rem == 0:
                res.append(stack.copy())
                return
            for i in range(start, n):
                if count[keys[i]] > 0 and keys[i] <= rem:
                    count[keys[i]] -= 1
                    stack.append(keys[i])
                    dfs(i, rem - keys[i])
                    count[keys[i]] += 1
                    stack.pop()
            return
        dfs(0, target)
        return res
