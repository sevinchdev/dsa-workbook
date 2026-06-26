def ContainsDuplicate(nums):
  for x in nums:
    for y in nums:
      if x == y:
        return True
      else:
        return False
      

num = ContainsDuplicate([1,2,3,1])
print(num)

num1 = [1,2,3,4]
print(ContainsDuplicate(num1))