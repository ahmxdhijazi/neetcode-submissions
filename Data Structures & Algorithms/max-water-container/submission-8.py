class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maximumArea = 0
        L, R = 0, len(heights) - 1


        while L<=R:
            height = min(heights[L], heights[R])
            width = R - L

            maximumArea = max(height*width, maximumArea)

            if heights[L]<=heights[R]:
                L+=1
            else:
                R-=1
    
        return maximumArea