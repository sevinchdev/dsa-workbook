"""
LeetCode 125 - Valid Palindrome
Difficulty: Easy

Pattern:
    Opposite Ends Two Pointers

Time: O(n)
Space: O(1)

Key Idea:
    Start one pointer from the left and one from the right.
    Skip non-alphanumeric characters.
    Compare characters ignoring case.
    If they differ, return False.
    Otherwise move both pointers inward.
"""

def is_palindrome(text):
  left = 0
  right = len(text) - 1

  while left < right:

    while left < right and not text[left].isalnum():
      left += 1

    while left < right and not text[right].isalnum():
      right -=1

    if text[left].lower() != text[right].lower():
      return False
    
    left += 1
    right -= 1

  return True

print(is_palindrome("A man, a plan, a canal: Panama"))
