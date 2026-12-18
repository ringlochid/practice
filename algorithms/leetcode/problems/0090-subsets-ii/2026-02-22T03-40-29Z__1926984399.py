class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans = []
        n = len(nums)
        nums.sort()
        FULL = 1 << n
        seen = set()

        for subsetIndex in range(FULL):
            curr = []
            code = ""
            for j in range(n):
                mask = 1 << j
                isSet = mask & subsetIndex
                if isSet != 0:
                    curr.append(nums[j])
            code = ','.join(str(c) for c in curr)
            if code not in seen:
                ans.append(curr)
                seen.add(code)
        return ans
