class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        i = 0
        while i < len(intervals):
            tmp = intervals[i]
            while i + 1 < len(intervals) and max(tmp) >= intervals[i + 1][0]:
                i += 1
                tmp += intervals[i]
            res.append([min(tmp), max(tmp)])
            i += 1
        return res