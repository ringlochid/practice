class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 1:
            return [0, 0] if nums[0] == target else [-1, -1]
        first_pos, last_pos = -1, -1
        found = False
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2
            if target == nums[mid]:
                found = True
            if target <= nums[mid]:
                r = mid
            else:
                l = mid + 1

        first_pos = r

        l, r = 0, len(nums) - 1

        while r > l:
            mid = (l + r) // 2 if (l + r) % 2 == 0 else (l + r) // 2 + 1
            if target == nums[mid]:
                found = True
            if target >= nums[mid]:
                l = mid
            else:
                r = mid - 1

        last_pos = l

        return [first_pos, last_pos] if found else [-1, -1]
