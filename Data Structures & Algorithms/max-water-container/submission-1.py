class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights)-1
        l, r = heights[i], heights[j]
        area = (j-i) * min(l,r)
        amax = area
        while (j-i) > 1:
            if l < r:
                i+=1
                l = heights[i]
                area = (j-i) * min(l,r)
                amax = max(area, amax)
            else:
                j-=1
                r = heights[j]
                area = (j-i) * min(l,r)
                amax = max(area, amax)
            # print(l, r, area)
        return amax