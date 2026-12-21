class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            w = r - l
            h = min(heights[l], heights[r])
            sample_area = w*h
            area = max(area, sample_area)
            if heights[l+1] > h:
                l+=1
                continue
            if heights[r-1] > h:
                r-=1
                continue
            l+=1
            r-=1
        return area
            
