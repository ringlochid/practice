class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        if not points:
            return 0

        # Sort balloons by their ending coordinate
        points.sort(key=lambda x: x[1])

        arrows = 1
        end = points[0][1]

        for x_start, x_end in points[1:]:
            # If current balloon starts after the last arrow's reach
            if x_start > end:
                arrows += 1
                end = x_end  # Shoot a new arrow at this balloon's end

        return arrows
