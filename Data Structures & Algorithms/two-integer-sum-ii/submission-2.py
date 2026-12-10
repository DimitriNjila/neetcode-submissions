class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # so i have an array of increasing numbers, and i want to return the two indices which add up to the desired number. 

        #Because the numbers are in increasing numbers I am thinking of two pointers. So the left pointer is initialized at 0 and moves right, while the right pointer is initialized at the end of the array, and moves inwards. Its almost like a binary search, becasue we know a solution exists, and we just keep searching inward. So what we do is we sum the two pointer, and if the sum is too large, we move the right pointer, and move the left one if its too small. 

        encountered = {}

        for i, num in enumerate(numbers):
            difference = target - num
            if difference in encountered:
                return [encountered[difference] + 1, i + 1]
            encountered[num] = i



        