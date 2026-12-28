# Given an integer array nums, find a subarray that has the largest product, and return the product.

# The test cases are generated so that the answer will fit in a 32-bit integer.

# Note that the product of an array with a single element is the value of that element.

 

# ​​​​​​​Example 1:

# Input:
#  nums = [2,3,-2,4]
# Output: 6
# Explanation: [2,3] has the largest product 6.
# Example 2:

# Input: nums = [-2,0,-1]
# Output: 0
# Explanation: The result cannot be 2, because [-2,-1] is not a subarray.




class Solution:
    def maxProduct(self, arr: list[int]) -> int:
        max_product = arr[0]
        min_product = arr[0]
        result = arr[0]

        for i in range(1, len(arr)):

            if arr[i] < 0:
                max_product, min_product = min_product, max_product

            max_product = max(arr[i], max_product * arr[i])
            min_product = min(arr[i], min_product * arr[i])

            result = max(result, max_product)

        return(result)
