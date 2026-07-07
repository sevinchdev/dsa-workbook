"""
LeetCode 25 - Remove Duplicates of Sorted Array
Difficulty: Easy

Pattern:
    Duplicate Detection

Time: O(n)
Space: O(n)

Key Idea:
    Create a set.
    Use it as lookup.
    If element is not in a set, then add.
"""

def removeDuplicates(nums):
  seen = set()

  for num in nums:
    if num not in seen:
      seen.add(num)

  return len(seen)

nums = [1,1,2]
print(removeDuplicates(nums))