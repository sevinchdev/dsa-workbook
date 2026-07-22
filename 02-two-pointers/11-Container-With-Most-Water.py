"""
LeetCode 11 - Container With Most Water
Difficulty: Medium

Pattern:
    Opposite Ends Two Pointers (Greedy Optimization)

Time: O(n)

Space: O(1)

Key Idea:
    Initialize two pointers at opposite ends of the array.
    Calculate the current container area using:
        width = right - left
        height = min(height[left], height[right])
    Update the maximum area found so far.
    Move the pointer pointing to the shorter line.
    Continue until the pointers meet.
"""

def maxArea(height):
  left = 0
  right = len(height) - 1

  best = 0

  while left < right:
    width = right - left

    current_height = min(height[left], height[right])

    area = width * current_height

    best = max(best, area)

    if height[left] < height[right]:
      left += 1
    else:
      right -= 1

  return best

height = [1,8,6,2,5,4,8,3,7]
print(maxArea(height))