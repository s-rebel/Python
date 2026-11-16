"""
Example 1: Replace Specific Characters

Problem Statement

Given a string "hello world", replace:

h with H

w with W """

str1 = "hello world"

table = str.maketrans("hw", "HW")

result = str1.translate(table)

print(result)

# Output
# Hello World

# Explanation
# str.maketrans("hw", "HW") creates a mapping.
# h is mapped to H.
# w is mapped to W.
# translate() applies the mapping.

# Complexity Analysis
# Time Complexity: O(n)
# Space Complexity: O(n)
# Where n is the length of the string.