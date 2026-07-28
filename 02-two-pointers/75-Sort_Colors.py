"""
LeetCode 75 - Sort Colors
Difficulty: Medium

Pattern:
    Dutch National Flag (Three-Way Partitioning)

Time: O(n)
Space: O(1)

Key Idea:
    Maintain four regions:
    | 0s | 1s | Unknown | 2s |

    low  -> next position for 0
    mid  -> current element being examined
    high -> next position for 2
"""

def sortColors(nums):
  low = 0
  mid = 0
  high = len(nums) - 1

  while mid <= high:

    if nums[mid] == 0:
      nums[low], nums[mid] = nums[mid], nums[low]
      low += 1
      mid += 1

    elif nums[mid] == 1:
      mid += 1

    else:
      nums[mid], nums[high] = nums[high], nums[mid]
      high -= 1

  return nums

nums = [2,0,2,1,1,0]
print(sortColors(nums))

    