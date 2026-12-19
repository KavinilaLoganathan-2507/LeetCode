# Given a number n, print Butterfly pattern using '*' character. The pattern contains 2n - 1 rows, with the upper half expanding from 1 to n stars on each side and the lower half contracting from n - 1 to 1 star on each side, with spaces separating the two halves.

# Examples:

# Input: n = 4
# Output:
# *     * 
# **   ** 
# *** *** 
# ******* 
# *** *** 
# **   ** 
# *     * 
# Explanation: The pattern contains 7 rows, expanding from 1 to 4 stars on each side and then contracting symmetrically.
# Input: n = 5 
# Output: 
# *       * 
# **     ** 
# ***   *** 
# **** **** 
# ********* 
# **** **** 
# ***   *** 
# **     ** 
# *       *
# Explanation: The pattern contains 9 rows, expanding from 1 to 5 stars on each side and then contracting symmetrically.

def print_butterfly(n: int) -> None:
    # Upper half (1 to n)
    for i in range(1, n + 1):
        stars = "*" * i
        spaces = " " * (2 * (n - i))
        print(stars + spaces + stars)

    # Lower half (n down to 1)
    for i in range(n, 0, -1):
        stars = "*" * i
        spaces = " " * (2 * (n - i))
        print(stars + spaces + stars)

print_butterfly(4)

