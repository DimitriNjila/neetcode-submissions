class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        mp = {}
        for i in range(len(nums)):
            if nums[i] in mp:
                mp[nums[i]] += 1
            else:
                mp[nums[i]] = 1
        a = [0] * (len(mp))
        j = 0
        for i in mp:
            a[j] = [i, mp[i]]
            j += 1
        a = sorted(a, key=lambda x: x[0],
                reverse=True)
        a = sorted(a, key=lambda x: x[1],
                reverse=True)        
        result = [a[i][0] for i in range(k)]  # Get the first K elements
        return result