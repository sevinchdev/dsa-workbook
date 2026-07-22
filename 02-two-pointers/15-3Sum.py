"""
LeetCode 15 - 3Sum
Difficulty: Medium

Pattern:
    Sorting + Fixed Pointer + Two Pointers

Time: O(n²)
Space: O(1) (excluding output)

Key Idea:
    1.Sort the array
    2.Fix one number
    3.Use two pointers to find remaining two numbers
    4.Skip duplicate fixed numbers
    5.Skip duplicate left/right values after finding a triplet
"""

def threeSum(nums):
  nums.sort()

  result = []

  for i in range(len(nums) - 2):

    if i > 0 and nums[i] == nums[i-1]:
      continue

    left = i + 1
    right = len(nums) - 1

    while left < right:

      current_sum = nums[i] + nums[left] + nums[right]

      if current_sum == 0:
        result.append([nums[i], nums[left], nums[right]])

        while left < right and nums[left] == nums[left + 1]:
          left += 1

        while left < right and nums[right] == nums[right - 1]:
          right -= 1

        left += 1
        right -= 1

      elif current_sum < 0:
        left += 1

      else:
        right -= 1

  return result

nums = [-1,0,1,2,-1,-4]
print(threeSum(nums))

nums1 = [0,1,1]
print(threeSum(nums1))