class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # for each element in the array, we want to compute the product of all the elements in the array except that element, and that product will be at the index of the excluded element. EX: [1, 2, 3, 4] => [24, 12, 8, 6]

        # My first thought was doing the product of the entire array and dividing by nums[i], but that cant work in the case where num[i] is zero, or if there are zeroes in the array

        # [1, 0, 5, 2] = 1*0*5*2 = 0/1 = 0, 

        # so the solution here, you compute prefix and postfix, and essentially you multiply the pre by post at each index to get the product. This particular solution saves memory by computing things directly in the output array as opposed to creating a prefix and postfix array with values. Another thing is for postfix we traverse the arrar in the opposite direction. 

        output = [1] * len(nums)

        prefix = 1
        for i in range(len(output)):
            output[i] = prefix
            prefix *= nums[i]
        postfix = 1

        for i in range(len(nums) -1, -1, -1):
            output[i] *= postfix
            postfix *= nums[i]
        
        return output
        