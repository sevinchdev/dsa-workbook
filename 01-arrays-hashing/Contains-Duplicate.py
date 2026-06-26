def ContainsDuplicate(nums):
  seen = set()
  for n in nums:
    if n in seen:
      return True
    seen.add(n)
  return False

num = ContainsDuplicate([1,2,3,1])
print(num)

num1 = [1,2,3,4]
print(ContainsDuplicate(num1))

# We keep a set of everything we have seen so far and we loop thorugh the list only once.
# Since we touch each element exactly once running time is O(n).
# 'in' check and 'add' are both O(1) on a set. 