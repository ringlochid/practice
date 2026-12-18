class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        def BS(l, r):
            if l > r:
                return False
            mid = (l + r) // 2
            if nums[mid] == target or nums[l] == target or nums[r] == target:
                return True
            if nums[mid] == nums[l] == nums[r]:
                return BS(l, mid - 1) or BS(mid + 1, r)
            if target > nums[l]:
                if nums[mid] >= nums[l] and nums[mid] < target:
                    return BS(mid + 1, r)
                else:
                    return BS(l, mid - 1)
            else:
                if nums[mid] <= nums[r] and nums[mid] > target:
                    return BS(l, mid - 1)
                else:
                    return BS(mid + 1, r)
            return False
        return BS(0, len(nums) - 1)
