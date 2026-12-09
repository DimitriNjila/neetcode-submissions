class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # given a k value, we want to return the top k elements. so if k is equal to 1, we return the elem which has the highest occurence. If its equal to 2 we return the top 2 and so on. 

        # im thinking we make our hash map with nums as key and occurence as vals, and then we return a list of values, in the hashset, and simply slice based on k. pretty straightforward. O(n) time and space
        import heapq

        occurences = {}

        for num in nums:
            if num in occurences:
                 occurences[num] += 1
            else:
                occurences[num] = 1
        return heapq.nlargest(k, occurences.keys(), key=occurences.get)

        