"""
LeetCode 643 - Maximum Average Subarray I
Difficulty: Easy

Pattern:
    Fixed-Size Sliding Window (Running Sum)

Time: O(n)
Space: O(1)

Key Idea:
    1.Build the first window of size k and calculate its sum.
    2.Store this sum as the current maximum sum.
    3.Slide the window one position at a time:
        • Remove the outgoing element.
        • Add the incoming element.
    4.Update the maximum window sum if the current window is larger.
    5.Return max_sum / k because the largest sum corresponds to the largest average
      when every window has the same fixed size.
"""

def findMaxAverage(nums, k):

  window_sum = sum(nums[:k])
  max_sum = window_sum

  left = 0
  for right in range(k, len(nums)):
    window_sum -= nums[left]
    window_sum += nums[right]

    max_sum = max(max_sum, window_sum)

    left += 1

  return max_sum / k 

nums = [1,12,-5,-6,50,3]
k = 4
print(findMaxAverage(nums, k))