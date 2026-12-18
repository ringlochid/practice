from math import gcd


class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:

        n = len(points)
        res = 1

        if n == 1:
            return 1
        for i in range(n - 1):
            map = defaultdict(int)
            for j in range(i + 1, n):
                slope = self._get_norm_slope(points[i], points[j])
                map[slope] += 1
                res = max(res, map[slope] + 1)
        return res

    def _get_norm_slope(self, p1, p2):
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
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

        return (dx, dy)
