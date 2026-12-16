class Solution:
    def maxProfit(self, prices: List[int]) -> int:


# First solution. two pointers, n^2 sltn. For each element in the list, we have a right pointer which we use to calculate the profit. if the right pointer is equal or smnaller than our i, we ignore it. Either way, once we calculate the profit, we move the pointer. we continue until we pass every element in the array. 
        

        max_profit = 0
        for i in range(len(prices)):
            left, right = i, len(prices) - 1
            
            while left < right:

                if prices[left] >= prices[right]:
                        right -= 1
                else:
                    profit = prices[right] - prices[left]
                    max_profit = max(profit, max_profit)
                    right -= 1

        return max_profit
        