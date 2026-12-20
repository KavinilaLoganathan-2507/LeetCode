

# Menu driven String operator 


def is_anagram(s1, s2):
    # LeetCode 242: Valid Anagram
    return sorted(s1) == sorted(s2)

def is_palindrome(s):
    # LeetCode 125: Valid Palindrome (alphanumeric only)
    cleaned = [char.lower() for char in s if char.isalnum()]
    return cleaned == cleaned[::-1]

def first_unique_char(s):
    # LeetCode 387: First Unique Character in a String
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    for i, char in enumerate(s):
        if counts[char] == 1:
            return i
    return -1

def length_of_longest_substring(s):
    # LeetCode 3: Longest Substring Without Repeating Characters
    seen = {}
    left = 0
    max_len = 0
    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len

def reverse_words(s):
    # LeetCode 151: Reverse Words in a String
    return " ".join(s.split()[::-1])

while True:
    print("\n--- String Operations Menu ---")
    print("1. Check Valid Anagram (LC 242)")
    print("2. Check Valid Palindrome (LC 125)")
    print("3. Find First Unique Character Index (LC 387)")
    print("4. Longest Substring Without Repeating Chars (LC 3)")
    print("5. Reverse Words in a String (LC 151)")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        s1 = input("Enter first string: ")
        s2 = input("Enter second string: ")
        print("Result:", is_anagram(s1, s2))

    elif choice == '2':
        s = input("Enter string: ")
        print("Result:", is_palindrome(s))

    elif choice == '3':
        s = input("Enter string: ")
        print("Index:", first_unique_char(s))

    elif choice == '4':
        s = input("Enter string: ")
        print("Max Length:", length_of_longest_substring(s))

    elif choice == '5':
        s = input("Enter sentence: ")
        print("Reversed:", reverse_words(s))

    elif choice == '6':
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
