# Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

 

# Example 1:


# Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
# Output: 6
# Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
# Example 2:

# Input: height = [4,2,0,3,2,5]
# Output: 9


# class Solution:
#     def trap(self, height: list[int]) -> int:

        ### total = 0

        ### for i in range(len(height)):

        ###     left_max = max(height[:i+1])
        ###     right_max = max(height[i:])

        ###     water = min(left_max, right_max) - height[i]

        ###     total += water
        ### return total 
        
# class Solution:
#     def trap(self, height: list[int]) -> int:
#         total = 0
#         n = len(height)

#         for i in range(n):
#             left_max = 0
#             right_max = 0

#             for j in range(i + 1):
#                 left_max = max(left_max, height[j])

#             for j in range(i, n):
#                 right_max = max(right_max, height[j])

#             water = min(left_max, right_max) - height[i]

#             if water > 0:
#                 total += water

#         return total


class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0

        total = 0

        while left < right:

            if height[left] < height[right]:

                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    total += left_max - height[left]

                left += 1

            else:

                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    total += right_max - height[right]

                right -= 1

        return total
