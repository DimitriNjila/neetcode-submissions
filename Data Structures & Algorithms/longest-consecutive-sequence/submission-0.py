class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)
        longest = 0

        for num in nums:
            # check if it is the start of a sequence
            if (num - 1) not in vals:
                length = 0
                while (num + length) in vals:
                    length += 1
                longest = max(length, longest)
        return longest
        