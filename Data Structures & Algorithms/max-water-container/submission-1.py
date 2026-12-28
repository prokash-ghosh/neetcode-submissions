class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights)-1
        maxarea = 0
        while i < j:
            width = j - i
            if heights[i] < heights[j]:
                height = heights[i]
                i += 1
            else:
                height = heights[j]
                j -= 1

            area = width * height
            if area > maxarea:
                maxarea = area
        return maxarea