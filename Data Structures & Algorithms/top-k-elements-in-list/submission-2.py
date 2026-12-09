import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numsHash = {}

        for num in nums:
            numsHash[num] = numsHash.get(num, 0) + 1
        return heapq.nlargest(k, numsHash, key=numsHash.get)
        
