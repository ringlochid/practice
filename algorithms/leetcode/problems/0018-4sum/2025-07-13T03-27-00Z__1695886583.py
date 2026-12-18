class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        k = len(nums)
        if k < 4:
            return []
        if k == 4:
            if sum(nums) == target:
                return [nums]
            else:
                return []
        for i in range(k - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, k - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                p1 = j + 1
                p2 = k - 1
                while p1 < p2:
                    s = nums[i] + nums[j] + nums[p1] + nums[p2]
                    if s > target:
                        p2 -= 1
                    elif s < target:
                        p1 += 1
                    else:
                        res.append([nums[i], nums[j], nums[p1], nums[p2]])
                        while p1 < p2 and nums[p1] == nums[p1 + 1]:
                            p1 += 1
                        while p1 < p2 and nums[p2] == nums[p2 - 1]:
                            p2 -= 1
                        p1 += 1
                        p2 -= 1
        return res
