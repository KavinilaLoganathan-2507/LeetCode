# Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".

# The testcases will be generated such that the answer is unique.

 

# Example 1:

# Input: s = "ADOBECODEBANC", t = "ABC"
# Output: "BANC"
# Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
# Example 2:

# Input: s = "a", t = "a"
# Output: "a"
# Explanation: The entire string s is the minimum window.
# Example 3:

# Input: s = "a", t = "aa"
# Output: ""
# Explanation: Both 'a's from t must be included in the window.
# Since the largest window of s only has one 'a', return empty string.

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        min_window = ""

        for i in range(len(s)):
            for j in range(i + 1, len(s) + 1):

                sub = s[i:j]

                valid = True

                for ch in t:
                    if sub.count(ch) < t.count(ch):
                        valid = False
                        break

                if valid:
                    if min_window == "" or len(sub) < len(min_window):
                        min_window = sub

        return (min_window)p-
