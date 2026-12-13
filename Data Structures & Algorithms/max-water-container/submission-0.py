class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        area = 0
        l, r = 0, len(heights) - 1
        while l < r:
            lh = heights[l]
            rh = heights[r]
            area = (r-l) * min(lh,rh)
            res = max(area, res)
            if lh < rh:
                l += 1
            elif rh < lh:
                r -= 1
            else:
                l += 1
        return res