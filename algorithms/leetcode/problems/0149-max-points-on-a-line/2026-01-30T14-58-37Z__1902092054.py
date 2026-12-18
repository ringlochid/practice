from typing import List
from collections import defaultdict
from math import gcd

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n

        res = 1
        for i in range(n - 1):
            cnt = defaultdict(int)
            same = 0
            best = 0
            x1, y1 = points[i]

            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx = x2 - x1
                dy = y2 - y1

                if dx == 0 and dy == 0:
                    same += 1
                    continue

                key = self._get_norm_slope(dx, dy)
                cnt[key] += 1
                best = max(best, cnt[key])

            res = max(res, best + same + 1)

        return res

    def _get_norm_slope(self, dx: int, dy: int):
        g = gcd(abs(dx), abs(dy))
        dx //= g
        dy //= g

        if dx < 0:
            dx = -dx
            dy = -dy
        elif dx == 0:
            dy = 1
        elif dy == 0:
            dx = 1

        return (dy, dx)
