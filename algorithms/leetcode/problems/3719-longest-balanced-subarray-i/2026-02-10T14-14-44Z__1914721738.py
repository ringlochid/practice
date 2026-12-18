class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        best = 0
        n = len(nums)
        for i in range(n - 1):
            visited = set()
            cnt_odd = 0
            cnt_even = 0
            for j in range(i, n):
                if nums[j] in visited:
                    if cnt_odd == cnt_even:
                        best = max(best, (j - i + 1))
                    continue
                if nums[j] % 2 == 0:
                    cnt_even += 1
                else:
                    cnt_odd += 1
                if cnt_odd == cnt_even:
                    best = max(best, (j - i + 1))
                visited.add(nums[j])
        return best
