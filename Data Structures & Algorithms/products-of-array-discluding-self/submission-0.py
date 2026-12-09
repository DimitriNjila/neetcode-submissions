class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productArray = []
        
        for i in range(len(nums)):
            remainingNumbers = nums[:i] + nums[i+1:]

            productArray.append(math.prod(remainingNumbers))


        return productArray



        