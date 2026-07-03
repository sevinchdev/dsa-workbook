"""
LeetCode 724 - Find Pivot Index
Difficulty: Easy

Pattern:
    Running Sum + Total Sum

Time: O(n)
Space: O(1)

Key Idea:
    Keep a running left sum.
    Compute a right sum as :
      total_sum - left_sum - nums[i]
"""

def find_pivot_index(nums):
  total_sum = sum(nums)

  left_sum = 0

  for i in range(0, len(nums)):
    right_sum = total_sum - left_sum - nums[i]

    if left_sum == right_sum:
      return i
    
    left_sum += nums[i]

  return -1

nums = [1,7,3,6,5,6]
print(find_pivot_index(nums))