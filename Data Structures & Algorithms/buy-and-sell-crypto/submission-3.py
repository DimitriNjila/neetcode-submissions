class Solution:
    def maxProfit(self, prices: List[int]) -> int:


# First solution. two pointers, n^2 sltn. For each element in the list, we have a right pointer which we use to calculate the profit. if the right pointer is equal or smnaller than our i, we ignore it. Either way, once we calculate the profit, we move the pointer. we continue until we pass every element in the array. 

# new solution is actually event simpler. still two pointers so good i got that. We keep the logic from earlier, where if the left is bigger than the right we move it, but this time we simply move the left pointer and change its val to the right one. From there we traverse the arr only once.
        
        left = 0
        right = 1
        max_profit = 0

        while right < len(prices):

            if prices[left] >= prices[right]:
                left = right
                right += 1
            else:
                profit = prices[right] - prices[left]
                max_profit = max(profit, max_profit)
                right += 1
        return max_profit


    
        