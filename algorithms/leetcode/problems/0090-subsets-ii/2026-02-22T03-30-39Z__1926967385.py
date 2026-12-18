class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        counter = Counter(nums)
        dis_nums = list(set(nums))
        dis_nums.sort()
        n = len(dis_nums)
        res = []

        def dfs(idx, curr):
            if idx == n:
                res.append(curr.copy())
                return
            k = dis_nums[idx]
            for i in range(counter[k] + 1):
                for _ in range(i):
                    curr.append(k)
                dfs(idx + 1, curr)
                for _ in range(i):
                    curr.pop()
            return

        dfs(0, [])
        return res
