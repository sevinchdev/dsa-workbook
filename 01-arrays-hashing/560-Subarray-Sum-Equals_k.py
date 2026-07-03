"""
LeetCode 560 - Subarray Sum Equals k 
Difficulty: Medium 

Pattern:
    Prefix Sum + Hash Map (Frequency Map)

Time: O(n)
Space: O(n)

Key Idea:
    Store frequencies of prefix sums.
    If (current_prefix - target) exists,
    then those previous prefixes form valid subarrays.
"""

def subarray_sum_equals_k(nums, k):
  prefix_count = {0:1}

  current_prefix = 0
  count = 0
  for num in nums:
    current_prefix += num

    needed = current_prefix - k

    if needed in prefix_count:
      count += prefix_count[needed]

    prefix_count[current_prefix] = (prefix_count.get(current_prefix, 0) + 1)

  return count

nums = [1,1,1]
k = 2
print(subarray_sum_equals_k(nums, k))

