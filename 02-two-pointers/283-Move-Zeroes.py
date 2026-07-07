"""
LeetCode 283 - Move Zeroes
Difficulty: Easy

Pattern:
    Slow/Fast Two Pointers

Time: O(n)
Space: O(1)

Key Idea:
    Key Idea:
    Use the fast pointer to scan every element.
    Whenever a non-zero element is found, write it to the position
    indicated by the slow pointer and move the slow pointer forward.
    After all non-zero elements have been moved to the front,
    fill the remaining positions with zeroes.
"""

def moveZeroes(nums):
  slow = 0

  for fast in range(len(nums)):
    if nums[fast] != 0:
      nums[slow] = nums[fast]
      slow += 1

  while slow < len(nums):
    nums[slow] = 0
    slow += 1

  return nums

print(moveZeroes([0,1,0,3,12]))