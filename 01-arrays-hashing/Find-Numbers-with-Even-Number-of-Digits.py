def findNumber(nums):
  count = 0
  str_nums = [str(num) for num in nums]
  for num in str_nums:
    if len(num) % 2 == 0:
      count += 1

  return count
  
nums = [12,345,2,6,7896]
print(findNumber(nums))
nums = [555,901,482,1771]
print(findNumber(nums))
