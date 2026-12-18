from sortedcontainers import SortedList


class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: List[int], indexDiff: int, valueDiff: int
    ) -> bool:
        def binary_search(sorted_list, n):
            if not sorted_list:
                return math.inf
            left_idx = bisect_left(sorted_list, n) - 1
            right_idx = left_idx + 1
            if len(sorted_list) <= right_idx:
                return sorted_list[left_idx]
            return (
                sorted_list[left_idx]
                if abs(sorted_list[left_idx] - n) <= abs(sorted_list[right_idx] - n)
                else sorted_list[right_idx]
            )

        sl = SortedList(nums[: indexDiff + 1])

        for i in range(len(sl) - 1):
            if abs(sl[i] - sl[i + 1]) <= valueDiff:
                return True

        l, r = 0, indexDiff + 1

        while 0 <= l <= r < len(nums):
            sl.remove(nums[l])
            if abs(binary_search(sl, nums[r]) - nums[r]) <= valueDiff:
                return True
            sl.add(nums[r])
            l += 1
            r += 1
        return False
