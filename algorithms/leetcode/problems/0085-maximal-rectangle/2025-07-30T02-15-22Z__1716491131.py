class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix:
            return 0

        m, n = len(matrix), len(matrix[0])
        max_area = 0
        height = [0] * n

        def largestRectangleArea(heights):
            stack = []
            max_area = 0
            heights.append(0)

            for i, h in enumerate(heights):
                while stack and h < heights[stack[-1]]:
                    height_idx = stack.pop()
                    width = i if not stack else i - stack[-1] - 1
                    max_area = max(max_area, heights[height_idx] * width)
                stack.append(i)

            heights.pop()
            return max_area

        for row in matrix:
            for i in range(n):
                height[i] = height[i] + 1 if row[i] == '1' else 0
            max_area = max(max_area, largestRectangleArea(height))

        return max_area
