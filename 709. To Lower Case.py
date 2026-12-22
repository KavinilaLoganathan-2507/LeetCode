# Given a string s, return the string after replacing every uppercase letter with the same lowercase letter.

 

# Example 1:

# Input: s = "Hello"
# Output: "hello"
# Example 2:

# Input: s = "here"
# Output: "here"
# Example 3:

# Input: s = "LOVEL

class Solution:
    def toLowerCase(self, s: str) -> str:
        result = ""
        for i in s:
            if i.isupper():
                result += i.lower()
            else:
                result += i
        return result 
