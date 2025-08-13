"""
Leetcode Problem: Reverse String (https://leetcode.com/problems/reverse-string/description/?envType=problem-list-v2&envId=string)
Difficulty: Easy

Write a function that reverses a string. The input string is given as an array of characters s.

You must do this by modifying the input array in-place with O(1) extra memory.

 Example 1:

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
Example 2:

Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
"""

def reverseString(s):
  #Since the string is list of charachters, we can use the two-pointer technique:
  #One pointer starts from the beginning(left), another one from the end(right)
  left, right = 0, len(s)-1

  while left<right:
    s[left],s[right] = s[right], s[left] #swap
    left+=1
    right-=1

# It works because:
# 1. It uses O(1) extra memory(only two integer variables)
# 2. The operation is in-place(we don't create a new array)
# 3.Time complexity is O(n), because we touch each element at most once