class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0,len(heights)-1
        res = 0
        while l<r:
            currArea = (r-l)*(min(heights[l], heights[r]))

            if min(heights[l], heights[r]) == heights[r]:
                r-=1
            else:
                l+=1
            res = max(res, currArea)
        
        return res
            