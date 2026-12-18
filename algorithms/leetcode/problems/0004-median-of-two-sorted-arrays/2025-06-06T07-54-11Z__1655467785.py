class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = nums1 + nums2
        for i in range(len(nums)):
            for j in range(len(nums)-i-1):
                if nums[j]>nums[j+1]:
                    a = nums[j]
                    nums[j] = nums[j+1]
                    nums[j+1] = a
        if len(nums)%2 != 0:
            return nums[len(nums)//2]
        else:
            return (nums[len(nums)//2-1]+nums[len(nums)//2])/2


        