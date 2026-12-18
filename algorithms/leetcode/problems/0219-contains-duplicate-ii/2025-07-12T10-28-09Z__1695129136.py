class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        ntoi = {}
        for i, n in enumerate(nums):
            if n in ntoi and i - ntoi[n] <= k:
                return True
            ntoi[n] = i
        return False
