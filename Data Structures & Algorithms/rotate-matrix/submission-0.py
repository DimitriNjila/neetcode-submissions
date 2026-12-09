class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        left, right = 0, len(matrix) - 1

        while left < right:
            #left = 0
            #right = 3
            for i in range(right - left):
                top, bottom = left, right

                #save the top left value
                topLeft = matrix[top][left + i]
                #5

                # Moving the bottom left into top left

                matrix[top][left + i] = matrix[bottom - i][left]

                # moving bottom right into bottom left

                matrix[bottom - i][left] = matrix[bottom][right - i]

                # moving top right into bottom right

                matrix[bottom][right - i] = matrix[top + i][right]

                #moving top left into top right 

                matrix[top + i][right] = topLeft
            right -= 1
            left += 1
        