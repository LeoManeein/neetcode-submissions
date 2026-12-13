class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        best = 0
        stack = []
        heights.append(0)
        for i in range(len(heights)):
            j = i
            while stack and heights[i] <= stack[-1][0]:
                height, j = stack.pop()
                area = height * (i - j)
                best = max(area, best)
            stack.append((heights[i], j))
        return best