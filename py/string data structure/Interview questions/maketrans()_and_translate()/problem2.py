"""Example 2: Replace All Vowels With *

Problem Statement

Given:

str1 = "welcome to python"

Replace all vowels (a, e, i, o, u) with *."""


str1 = "welcome to python"

table = str.maketrans("aeiou", "*****")

result = str1.translate(table)

print(result)

# Output
# w*lc*m* t* pyth*n

# Explanation
# str.maketrans("aeiou", "*****") creates character mappings.
# a, e, i, o, u are mapped to *.
# translate() applies the mapping.

# Complexity Analysis
# Time Complexity: O(n)
# Space Complexity: O(n)