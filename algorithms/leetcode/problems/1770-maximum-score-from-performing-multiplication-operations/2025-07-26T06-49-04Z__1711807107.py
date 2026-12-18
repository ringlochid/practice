class Solution:
    def maximumScore(self, nums: List[int], multipliers: List[int]) -> int:
        mem = {}
        def maxscore(p1, p2, i):
            if i == len(multipliers):
                return 0
            if p1 == p2:
                return nums[p1] * multipliers[i]
            if (p1, p2, i) not in mem:
                mem[(p1, p2, i)] = max(nums[p1] * multipliers[i] + maxscore(p1 + 1, p2, i + 1), nums[p2] * multipliers[i] + maxscore(p1, p2 - 1, i + 1))
            return mem[(p1, p2, i)]
        return maxscore(0, len(nums) - 1, 0)