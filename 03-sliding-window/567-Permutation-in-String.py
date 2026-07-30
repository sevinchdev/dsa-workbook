"""
LeetCode 567 - Permutation in String
Difficulty: Medium

Pattern:
    Fixed-Size Sliding Window (Frequency Counter)

Time: O(n)
Space: O(1)

Key Idea:
    1.If s1 is longer than s2, a permutation cannot exist.
    2.Build a frequency array for s1 (target) and the first window of s2.
    3.Compare both frequency arrays.
    4.Slide the window one character at a time:
        • Remove the outgoing character from the window frequency.
        • Add the incoming character to the window frequency.
    5.After each slide, compare the two frequency arrays.
    6.If they match, a permutation of s1 exists in s2, so return True.
    7.If no matching window is found, return False.
"""

def checkInclusion(s1, s2):

  if len(s1) > len(s2):
    return False

  target = [0] * 26
  window = [0] * 26

  for i in range(len(s1)):
    target[ord(s1[i]) - ord('a')] += 1
    window[ord(s2[i]) - ord('a')] += 1

  if window == target:
    return True

  left = 0
  for right in range(len(s1), len(s2)):

    window[ord(s2[left]) - ord('a')] -= 1
    window[ord(s2[right]) - ord('a')] += 1

    left += 1

    if window == target:
      return True

  return False

s1 = "ab"
s2 = "eidbaooo"
print(checkInclusion(s1, s2))


     

    