class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        for i, n in enumerate(nums):
            difference = target - n
            if difference in h:
                return [h[difference], i]
            h[n] = i
        return