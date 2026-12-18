from sortedcontainers import SortedList


class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: List[int], indexDiff: int, valueDiff: int
    ) -> bool:

        window = SortedList()

        for i, x in enumerate(nums):
            pos = window.bisect_left(x)

            if pos < len(window) and window[pos] - x <= valueDiff:
                return True

            if pos > 0 and x - window[pos - 1] <= valueDiff:
                return True

            window.add(x)

            if len(window) > indexDiff:
                window.remove(nums[i - indexDiff])

        return False
