"""

LeetCode 424 - Longest Repeating Character Replacement

Difficulty: Medium

Pattern:

    Variable-Size Sliding Window + Frequency Map

Time: O(n)

Space: O(1)

Key Idea:

    1. Use two pointers, left and right, to maintain a variable-size window.

    2. Maintain a frequency map that stores how many times each character
       appears inside the current window.

    3. Track the frequency of the most common character in the window.

    4. The number of characters that need to be replaced is:

           window_size - max_frequency

    5. If the number of required replacements becomes greater than k,
       the window is invalid, so shrink it from the left.

    6. After restoring validity, update the maximum window length.

    7. Return the maximum length found.

"""

def characterReplacement(s, k):
  left = 0
  max_len = 0

  max_frequency = 0
  frequency_map = {}

  for right in range(len(s)):
    frequency_map[s[right]] = frequency_map.get(s[right], 0) + 1

    max_frequency = max(max_frequency, frequency_map[s[right]])

    while right - left + 1 - max_frequency > k:

      frequency_map[s[left]] -= 1

      if frequency_map[s[left]] == 0:
        del frequency_map[s[left]]

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len

s = "ABAB"
k = 2

print(characterReplacement(s, k))