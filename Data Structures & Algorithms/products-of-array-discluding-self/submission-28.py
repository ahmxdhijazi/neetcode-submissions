class Solution:
    # result = [] append the product of the entire array, divide index i append to results[i] - space complexity if zero, no division

    # leftproduct array: take that number mulitply by everything to the right of it.
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftproductarray = []
        temp = 1
        #left product array
        for num in nums:
            leftproductarray.append(temp)
            temp = temp * num

        #with the correct array, we can multiply
        right_product = 1 
        for i in range(len(nums)-1, -1, -1):
            leftproductarray[i] *= right_product
            right_product *= nums[i]
            

        return leftproductarray

        
    #original : [-1, 0, 3]
    #left :     [1, -1, 0]
        