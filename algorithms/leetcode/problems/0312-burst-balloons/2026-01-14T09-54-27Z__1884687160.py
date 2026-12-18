class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)
        mem = {}

        def calScore(l, m, r):
            nonlocal n
            mid = nums[m]
            le = 1 if l < 0 else nums[l]
            ri = 1 if r >= n - 1 else nums[r]
            return le * mid * ri

        def maxGain(l, r):
            if r - l < 2:
                return 0
            if (l, r) in mem:
                return mem[(l, r)]
            if r - l == 2:
                m = (l + r) // 2
                mem[(l, r)] = calScore(l, m, r)
                return mem[(l, r)]
            mem[(l, r)] = max(calScore(l, mid, r) + maxGain(l, mid) + maxGain(mid, r) for mid in range(l + 1, r))
            return mem[(l, r)]

        return maxGain(0, n - 1)
        
