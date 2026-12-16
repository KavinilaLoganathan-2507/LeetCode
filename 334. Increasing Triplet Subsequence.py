# You are given an integer array nums.

# Return true if there exists a triple of indices (i, j, k) such that i < j < k and nums[i] < nums[j] < nums[k]. If no such indices exists, return false.

 

# Example 1:

# Input:
# nums = [1, 2, 3, 4, 5]

# Output: true
# Explanation: Any triplet where i < j < k is valid.
# Example 2:

# Input:
# nums = [5, 4, 3, 2, 1]

# Output: false
# Explanation: No triplet exists.
# Example 3:

# Input:
# nums = [2, 1, 5, 0, 4, 6]

# Output: true
# Explanation: One of the valid triplet is (1, 4, 5), because nums[1] == 1 < nums[4] == 4 < nums[5] == 6.

class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        table = [1] * n
        for i in range(n):
            for j in range(i):
                for k in range(j):
                    if nums[k] < nums[j] < nums[i]:
                        table[i] = max(table[i] , table[j] +1 , table[k] + 2)
        return bool(table and table[i] >= 3)
