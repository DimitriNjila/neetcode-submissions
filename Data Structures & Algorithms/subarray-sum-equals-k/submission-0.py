class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # for this problem, you use prefix sums I believe. You essentially want to keep track of prefix sums, and then im thinking you use a hashmap with occurences to track the total number of. So i think something like once the condition is met once, we create an index in our dict, and set the val to one, andf then we add more as we go, thern finally return the occurence. 

        # prefix sum is sum of i plus sum of everything up until i-1
        # ex: [1, 2, 3, 4] => [1, 3, 6, 10]

        # the algo would gon as such. you look at the num you have, and then figure out how much is needed to reach the numnber you want. From there you move the cursor until you achieve it?

        result = 0
        curSum = 0
        prefixSums = { 0: 1 }

        for number in nums:
            curSum += number
            difference = curSum - k

            result += prefixSums.get(difference, 0)
            prefixSums[curSum] = 1 + prefixSums.get(curSum, 0)

        return result