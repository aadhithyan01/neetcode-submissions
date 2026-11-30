class Solution:
    def maxArea(self, heights: List[int]) -> int:
        width = right=len(heights)-1
        left = 0
        MaxArea = width * min(heights[left],heights[right])
        while left < right:
            if heights[left] > heights[right]:
                right -= 1
            else:
                left +=1    
            Area = (right - left) *min(heights[left],heights[right])
            MaxArea = max(Area,MaxArea)
        return MaxArea