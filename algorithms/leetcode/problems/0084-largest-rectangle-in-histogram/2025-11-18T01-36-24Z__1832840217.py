class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        res = 0
        stack = []
        for i, h in enumerate(heights):
            while stack and h < stack[-1][0]:
                currh, curri = stack.pop()
                left_boundary = -1 if not stack else stack[-1][1]
                currw = i - left_boundary - 1
                res = max(res, currw * currh)
            stack.append((h, i))
        return res
