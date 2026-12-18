class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # O(nlogn) Solution
        bucket = []

        def lower_bound(tar):
            l, r = 0, len(bucket) - 1
            ans = len(bucket)
            while l <= r:
                m = (l + r) // 2
                if bucket[m] >= tar:
                    ans = m
                    r = m - 1
                else:
                    l = m + 1
            return ans

        bucket.append(nums[0])

        for i in range(1, len(nums)):
            if nums[i] > bucket[-1]:
                bucket.append(nums[i])
            else:
                bucket[lower_bound(nums[i])] = nums[i]
        return len(bucket)
