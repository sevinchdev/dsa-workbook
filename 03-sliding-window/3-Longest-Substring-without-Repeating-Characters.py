"""

LeetCode 3 - Longest Substring Without Repeating Characters

Difficulty: Medium

Pattern:

    Variable-Size Sliding Window + Hash Set

Time: O(n)

Space: O(n)

Key Idea:

    1. Use two pointers, left and right, to maintain a sliding window.

    2. Expand the window by moving the right pointer and adding each character
       to a hash set.

    3. If the character already exists in the set, the window becomes invalid
       because it contains a repeated character.

    4. Shrink the window from the left until the duplicate character is removed
       and the window becomes valid again.

    5. After restoring validity, update the maximum window length.

    6. Return the maximum length found.

"""

def lengthOfLongestSubstring(s):
  left = 0
  max_len = 0
  seen = set()

  for right in range(len(s)):

    while s[right] in seen:
      seen.remove(s[left])

      left += 1

    seen.add(s[right])

    max_len = max(max_len, right - left + 1)

  return max_len

s = "abcabcbb"
print(lengthOfLongestSubstring(s))

