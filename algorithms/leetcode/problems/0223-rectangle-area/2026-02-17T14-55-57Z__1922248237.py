class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        overlap = 0
        a_x_len, a_y_len = ax2 - ax1, ay2 - ay1
        b_x_len, b_y_len = bx2 - bx1, by2 - by1
        

        x_axis_overlap, y_axis_overlap = 0, 0

        if bx1 >= ax2 or bx2 <= ax1:
            x_axis_overlap = 0
        elif bx1 <= ax1:
            x_axis_overlap = bx2 - ax1
        else:
            x_axis_overlap = ax2 - bx1
        
        if by1 >= ay2 or by2 <= ay1:
            y_axis_overlap = 0
        elif by2 >= ay2:
            y_axis_overlap = ay2 - by1
        else:
            y_axis_overlap = by2 - ay1

        x_axis_overlap = min(x_axis_overlap, a_x_len, b_x_len)
        y_axis_overlap = min(y_axis_overlap, a_y_len, b_y_len)

        return a_x_len * a_y_len + b_x_len * b_y_len - x_axis_overlap * y_axis_overlap
            