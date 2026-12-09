class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        productArray = [1] * n

        leftProduct = 1
        for i in range(n):
            productArray[i] = leftProduct
            leftProduct *= nums[i]

        rightProduct = 1
        for i in range(n - 1, -1, -1):
            productArray[i] *= rightProduct
            rightProduct *= nums[i]
        
        return productArray
        
        



        