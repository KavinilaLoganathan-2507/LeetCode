
# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".

 

# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:

# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.



class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:

        result = ""

        for i in range(len(strs[0])):
            ch = strs[0][i]

            for word in strs:
                if i >= len(word) or word[i] != ch:
                    return result
                    exit()

            result += ch

        return result


# strs = ["flower", "flow", "flight"]

# result = ""

# for i in range(len(strs[0])):
#     ch = strs[0][i]

#     for word in strs:
#         if i >= len(word) or word[i] != ch:
#             print(result)
#             exit()

#     result += ch

# print(result)
        
