class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0:
            return False

        n = len(nums)
        FULL = (1 << n) - 1
        sec = sum(nums) // k

        subsets_sumsec = []
        mask_sumsec = []
        curr_el = []

        def backtracking(idx, curr_sum, curr_el):
            if curr_sum == sec:
                subsets_sumsec.append(curr_el.copy())
            if curr_sum > sec:
                return
            for i in range(idx, n):
                curr_el.append(i)
                backtracking(i + 1, curr_sum + nums[i], curr_el)
                curr_el.pop()
            return

        def encode(a):
            m = 0
            for idx in a:
                m |= 1 << idx
            return m

        def check(cover, mask):
            return cover & mask == 0

        def apply(cover, mask):
            return cover | mask

        @cache
        def dfs(cover):
            if cover == FULL:
                return True

            acc = 0

            for m in mask_sumsec:
                if not check(cover, m):
                    continue
                nmask = apply(cover, m)
                if dfs(nmask):
                    return True
            return False

        backtracking(0, 0, curr_el)

        for s in subsets_sumsec:
            mask_sumsec.append(encode(s))

        return dfs(0)
            