class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]
        res = []
        i = 0
        while i < len(intervals) and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        if i < len(intervals) and intervals[i][0] <= newInterval[0]:
            tmp = [intervals[i][0], newInterval[1]]
            while i < len(intervals) and intervals[i][0] <= newInterval[1]:
                tmp[1] = max(tmp[1], intervals[i][1])
                i += 1
            res.append(tmp)
        elif i < len(intervals) and intervals[i][0] <= newInterval[1]:
            tmp = newInterval
            while i < len(intervals) and intervals[i][0] <= newInterval[1]:
                tmp[1] = max(tmp[1], intervals[i][1])
                i += 1
            res.append(tmp)
        else:
            res.append(newInterval)

        while i < len(intervals):
            res.append(intervals[i])
            i += 1
        return res
