class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        distance = math.inf
        res = 0
        nums.sort()
        l = len(nums) - 1
        for i in range(l - 1):
            if i >= 1 and nums[i] == nums[i - 1]:
                continue
            left = i + 1
            right = l
            while left < right:
                s = nums[i] + nums[left] + nums[right]
                if abs(s - target) < distance:
                    res = s
                    distance = abs(s - target)
                if s > target:
                    right -= 1
                elif s < target:
                    left += 1
                else:
                    return s
        return res