# You are given a string s that consists of lower case English letters and brackets.

# Reverse the strings in each pair of matching parentheses, starting from the innermost one.

# Your result should not contain any brackets.

 

# Example 1:

# Input: s = "(abcd)"
# Output: "dcba"
# Example 2:

# Input: s = "(u(love)i)"
# Output: "iloveu"
# Explanation: The substring "love" is reversed first, then the whole string is reversed.
# Example 3:

# Input: s = "(ed(et(oc))el)"
# Output: "leetcode"
# Explanation: First, we reverse the substring "oc", then "etco", and finally, the whole string.

class Solution(object):
    def reverseParentheses(self, s):
     
        st = []
        res = []

        for ch in s:
            if ch == '(':
                st.append(len(res))
            elif ch == ')':
                start = st.pop()
                end = len(res) - 1
                self.reverse(res, start, end)
            else:
                res.append(ch)

        return ''.join(res)

    def reverse(self, sb, start, end):
        while start < end:
            sb[start], sb[end] = sb[end], sb[start]
            start += 1
            end -= 1
