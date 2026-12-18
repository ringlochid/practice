class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []

        for curr in intervals:
            if not res or res[-1][1] < curr[0]:
                res.append(curr)
            else:
                res[-1][1] = max(res[-1][1], curr[1])
        return res
