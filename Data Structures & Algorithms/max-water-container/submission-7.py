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
            else:
                r-=1
            
             
        return area -1
            
