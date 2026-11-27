class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        l = 0

        for r in range(len(heights) -1, -1, -1):
            while l < r:
                height = min(heights[r], heights[l])
                current_area = height * (r-l)
                area = max(area, current_area)
                if heights[l] < heights[r]:
                    l+=1
                else:
                    r-=1

        return area
