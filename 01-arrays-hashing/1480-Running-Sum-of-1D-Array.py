"""
LeetCode 1480 - Running Sum of 1D Array
Difficulty: Easy

Pattern:
    Running Sum

Time: O(n)
Space: The algorithm uses O(n) space because it returns an array of size n. 
       If we ignore the required output, the auxiliary space is O(1).

Key Idea:
    Accumulate a running total while traversing an array once.
"""

"""When Space is O(n)"""
def running_sum(nums):
  prefix_array = [0] * len(nums)

  prefix_array[0] = nums[0]

  for i in range(1, len(nums)):
    prefix_array[i] = prefix_array[i-1] + nums[i]

  return prefix_array

nums = [1,2,3,4]
print(running_sum(nums))

"""When Space is O(1)"""
def running_sum(nums):
  for i in range(1,len(nums)):
    nums[i] += nums[i-1]

  return nums

nums = nums = [1,1,1,1,1]
print(running_sum(nums))