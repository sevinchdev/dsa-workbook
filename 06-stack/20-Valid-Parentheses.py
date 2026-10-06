"""
LeetCode 20 - Valid Parentheses

Difficulty: Easy

Pattern:

    Stack + Matching Pairs

Time: O(n)

Space: O(n)

Key Idea:

    1. Use a stack to store unresolved opening brackets.

    2. Push every opening bracket onto the stack.

    3. For a closing bracket, check whether the stack is
       non-empty and whether its top matches the closing bracket.

    4. If it matches, pop the opening bracket.

    5. If there is a mismatch or the stack is empty when a
       closing bracket appears, return False.

    6. At the end, the stack must be empty.
"""

def isValid(s):
  stack = []
  closeToOpen = {'}':'{', ']':'[', ')':'('}

  for c in s:
    if c in closeToOpen:
      if stack and stack[-1] == closeToOpen[c]:
        stack.pop()
      else:
        return False

    else:
      stack.append(c)

  return True if not stack else False

print(isValid("{(])}"))