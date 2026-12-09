class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left = height[left]
        max_right = height[right]
        total_water = 0

        while left < right:
            if max_left < max_right:
                left += 1
                if height[left] > max_left:
                    max_left = height[left]
                else:
                    total_water += max_left - height[left]
            else:
                right -= 1
                if height[right] > max_right:
                    max_right = height[right]
                else:
                    total_water += max_right - height[right]
        return total_water

        