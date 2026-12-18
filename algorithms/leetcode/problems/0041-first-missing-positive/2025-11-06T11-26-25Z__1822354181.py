class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.append(0)
        k = len(nums)

        def insert(par, idx):
            if idx < 0 or idx >= k:
                return
            if (nums[idx] < 0 and nums[idx] >= k) or nums[idx] == idx:
                nums[idx] = idx
                return
            nums[par] = -1
            insert(idx, nums[idx])
            nums[idx] = idx
            return

        for i in range(k):
            if (nums[i] < 0 and nums[i] >= k) or nums[i] == i:
                continue
            insert(i, nums[i])

        res = k

        for n in nums:
            if n < 0 or n >= k - 1:
                continue
            if nums[n + 1] != n + 1:
                res = min(res, n + 1)
        return res
