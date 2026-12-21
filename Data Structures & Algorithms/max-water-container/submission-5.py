class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            w = r - l
            min_h = min(heights[l], heights[r])
            sample_area = w*min_h
            area = max(area, sample_area)
            if heights[l] == min_h:
                l+=1
                continue
            if heights[r] == min_h :
                r-=1
                continue
            
             
        return area
            
