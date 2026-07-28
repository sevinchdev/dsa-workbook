"""
Leetcode 16 - 3Sum Closest

Difficulty: Medium

Pattern:
    Sorted Fixed Pointer + Opposite Ends Two Pointers

Time: O(n²)

Space: O(1)

Key Idea:
    Instead of searching for an exact target like 3Sum,
    keep track of the triplet whose sum has the smallest
    absolute difference from the target.
"""

def threeSumClosest(nums, target):
  nums.sort()

  best_sum = nums[0] + nums[1] + nums[2]
  

  for i in range(len(nums) - 2):
    left = i + 1
    right = len(nums) - 1

    while left < right:

      current_sum = nums[i] + nums[left] + nums[right]


      if abs(current_sum - target) < abs(best_sum - target):
        best_sum = current_sum

      if current_sum < target:
        left +=1

      elif current_sum > target:
        right -= 1

      else:
        return best_sum

  return best_sum

nums = [-1,2,1,-4]
target = 1
print(threeSumClosest(nums, target))