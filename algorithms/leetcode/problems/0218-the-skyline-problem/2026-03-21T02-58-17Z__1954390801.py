from sortedcontainers import SortedList


class Solution:
    def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
        event_points = []
        for s, e, v in buildings:
            event_points.append((s, 1, v))
            event_points.append((e, 0, v))

        event_points.sort(key=lambda x: (x[0], -x[1], x[2]))

        sort_list = SortedList([0])
        key_points = []

        for pos, is_start, value in event_points:
            if is_start:
                if value > sort_list[-1]:
                    if key_points and key_points[-1][0] == pos:
                        key_points.pop()
                    key_points.append([pos, value])
                sort_list.add(value)
                continue
            sort_list.remove(value)
            if value > sort_list[-1]:
                if key_points and key_points[-1][0] == pos:
                    key_points.pop()
                key_points.append([pos, sort_list[-1]])
        return key_points
