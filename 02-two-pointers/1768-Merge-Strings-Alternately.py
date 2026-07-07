"""
LeetCode 1768 - Merge Strings Alternately
Difficulty: Easy

Pattern:
    Merge Using Two Pointers

Time: if len(word1) = n and len(word2) = m, then time complexity is O(n+m)
Space: Space complexity is O(n+m) too.

Key Idea:
    Key Idea:
    Use one pointer for each string.
    Append characters alternately while both strings have characters.
    After one string ends, append the remaining characters of the other string.
    Join the list and return resulting string.
"""

def mergeAlternately(word1, word2):
  i = 0
  j = 0

  result = []

  while i < len(word1) and j < len(word2):

    result.append(word1[i])
    result.append(word2[j])

    i += 1
    j += 1

  while i < len(word1):
    result.append(word1[i])
    i += 1

  while j < len(word2):
    result.append(word2[j])
    j += 1

  return "".join(result)

word1 = "abc"
word2 = "pqr"
print(mergeAlternately(word1, word2))