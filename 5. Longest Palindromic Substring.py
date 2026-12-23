# Given a string s, return the longest palindromic substring in s.

 

# Example 1:

# Input: s = "babad"
# Output: "bab"
# Explanation: "aba" is also a valid answer.
# Example 2:

# Input: s = "cbbd"
# Output: "bb"



class Solution:
    def longestPalindrome(self, s: str) -> str:


            longest = ""

            for i in range(len(s)):
                for j in range(i + 1, len(s) + 1):

                    sub = s[i:j]

                    if sub == sub[::-1]:
                        if len(sub) > len(longest):
                            longest = sub

            return (longest)
