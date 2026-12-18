class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def dfs(l, r):
            if l == r:
                return nums[l]
            if l > r:
                return 0
            return max(nums[l] + dfs(l + 2, r), dfs(l + 1, r))

        n = len(nums)

        return max(dfs(1, n - 1), nums[0] + dfs(2, n - 2))
            