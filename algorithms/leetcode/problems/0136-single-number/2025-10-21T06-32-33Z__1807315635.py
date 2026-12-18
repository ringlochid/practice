class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen = set()
        res = set()
        for n in nums:
            res.add(n)
            if n in seen:
                res.remove(n)
            seen.add(n)
        return list(res)[0]