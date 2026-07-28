"""
LeetCode 42 - Trapping Rain Water
Difficulty: Hard

Pattern:
    Opposite Ends + Running Maximum

Time: O(n)
Space: O(1)

Key Idea:
    Water trapped above a bar depends on the tallest wall
    seen from the left and the tallest wall seen from the right.

    Water Level = min(left_max, right_max)

    Trapped Water = Water Level - Current Height
"""

def trap(height):
  left, right = 0, len(height) - 1

  left_max, right_max = 0, 0

  water = 0

  while left < right:

    if left_max <= right_max:

      left_max = max(left_max, height[left])
      water += left_max - height[left]
      left += 1

    else:

      right_max = max(right_max, height[right])
      water += right_max - height[right]
      right -= 1

  return water

height = [0,1,0,2,1,0,1,3,2,1,2,1]
print(trap(height))