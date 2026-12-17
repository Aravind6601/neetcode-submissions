class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = 0

        for i in range(len(heights) + 1):
            curr = heights[i] if i < len(heights) else 0

            while stack and heights[stack[-1]] > curr:
                h = heights[stack.pop()]
                w = i if not stack else i - stack[-1] - 1
                res = max(res, h * w)

            stack.append(i)

        return res