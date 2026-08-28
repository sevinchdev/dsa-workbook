"""

LeetCode 1004 - Max Consecutive Ones III

Difficulty: Medium

Pattern:

    Variable-Size Sliding Window (Violation Count)

Time: O(n)

Space: O(1)

Key Idea:

    1. Use two pointers, left and right, to maintain a sliding window.

    2. Expand the window by moving the right pointer.

    3. Count the number of zeros inside the current window because each zero
       represents one element that must be flipped.

    4. If the number of zeros becomes greater than k, the window becomes
       invalid, so shrink it from the left until the number of zeros is
       at most k again.

    5. After restoring validity, update the maximum window length.

    6. Return the maximum length found. This represents the longest sequence
       of ones that can be obtained after flipping at most k zeros.

"""

def longestOnes(nums, k):
  left = 0
  max_len = 0

  violations_count = 0

  for right in range(len(nums)):

    if nums[right] == 0:
      violations_count += 1

    while  violations_count > k:

      if nums[left] == 0:
        violations_count -= 1

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len

nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]
k = 3
print(longestOnes(nums, k))

