"""
LeetCode 76 - Minimum Window Substring

Difficulty: Hard

Pattern:

    Variable-Size Sliding Window (Frequency Map + Have/Need)

Time: O(n)

Space: O(k)

Key Idea:

    1. Build a frequency map (`need`) for the characters required from `t`.

    2. Expand the window by moving the right pointer and track
       character frequencies in the current window.

    3. Maintain `formed` to count how many distinct character
       requirements have been completely satisfied.

    4. Once `formed == required`, the window is valid.

    5. While the window remains valid:
       • Save the current minimum window.
       • Remove the leftmost character.
       • If removing it breaks a required frequency, decrease `formed`.
       • Move the left pointer forward.

    6. Continue expanding until the entire string has been processed.

    7. Return the smallest valid window found.

Core Rule:

    Expand until VALID → shrink while VALID → keep the smallest window.

Important:

    `need` = required frequencies
    `window` = current frequencies
    `formed` = number of satisfied distinct requirements
    `required` = total number of distinct requirements
"""

def minWindow(s,t):
  left = 0

  need = {}

  window = {}
  formed = 0

  for i in range(len(t)):
    need[t[i]] = need.get(t[i], 0) + 1

  required = len(need)

  min_len = float('inf')
  start = 0

  for right in range(len(s)):
    window[s[right]] = window.get(s[right], 0) + 1

    if s[right] in need and window[s[right]] == need[s[right]]:
      formed += 1

    while required == formed:

      if right - left + 1 < min_len:
        min_len = right - left + 1
        start = left

      window[s[left]] -= 1

      if s[left] in need and window[s[left]] < need[s[left]]:
        formed -= 1

      if window[s[left]] == 0:
        del window[s[left]]

      left += 1

  if min_len == float('inf'):
    return ''

  return s[start:start + min_len]

s = "ADOBECODEBANC"
t = "ABC"
print(minWindow(s,t))