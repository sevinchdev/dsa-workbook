def getConcatenation(nums):
  ans = nums + nums
  return ans

nums = [1,2,1]
print(getConcatenation(nums))


nums1 = [1,2,3,4]
print(getConcatenation(nums1))

# Python allocates a brand new list then copies every element from
# nums one by one. It does the same thing one more time. 
# So nums has n elements and by copying it twice it becomes 2n.
# However O(2n) is linear and equal to O(n) because big-O cares about
# growth rate, not exact operation counts.
