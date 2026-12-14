class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # so here we need to traverse the arr and find the length of the longest consecutive sequence. the sequence does not account for arrays initial order at all. [0,3,2,5,4,6,1,1] has a length of 7. so essentially the way im thinking of solving this problem is with a set. I will simply add every number to the set, and while traversing, ill check if i plus 1 or i minus one is i the set. if it is, I increment my length by one. lols pretty easy.


        encountered = set(nums)
        longest_length = 0

        for number in nums:
            if (number - 1) not in encountered:

                length = 1
                while (number + length) in encountered:
                    length += 1
                longest_length = max(length, longest_length)
            encountered.add(number)

        return longest_length

        