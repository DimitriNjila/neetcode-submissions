class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # given a heights array, I am asked to return the area of the max recipient of water that is possible. Based on the example, I want to take the min between both heights and multiply that by the difference between them. The approach I am thinking about is to use two pointers. One at the beginning and one at the end. For the left pointer, if the height to the right is higher, then its possible there is a bigger area so we shift it right. the same for the right pointer but we move it to the left instead. We keep going until we get a max

        left, right = 0, len(heights) - 1
        max_area = 0

        while left < right:
            width = right - left

            area = width *min (heights[left], heights[right])
            max_area = max(area, max_area)

            if heights[left] < heights[right]: 
                left += 1
            else:
                right -= 1

        return max_area



        



        