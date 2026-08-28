"""

LeetCode 904 - Fruit Into Baskets

Difficulty: Medium

Pattern:

    Variable-Size Sliding Window + Frequency Map

Time: O(n)

Space: O(n)

Key Idea:

    1. Use two pointers, left and right, to maintain a variable-size window.

    2. Maintain a frequency map containing the fruit types currently
       inside the window.

    3. Since we have only two baskets, the window can contain at most
       two distinct fruit types.

    4. Expand the window by moving the right pointer and updating the
       frequency of the current fruit.

    5. If the window contains more than two distinct fruit types, it becomes
       invalid, so shrink the window from the left.

    6. Remove a fruit type from the frequency map when its frequency becomes
       zero.

    7. After restoring validity, update the maximum window length.

    8. Return the maximum number of fruits that can be collected.

"""

def totalFruit(fruits):
  left = 0
  max_len = 0

  frequency_map = {}

  for right in range(len(fruits)):
    frequency_map[fruits[right]] = frequency_map.get(fruits[right], 0) + 1

    while len(frequency_map) > 2:
      frequency_map[fruits[left]] -= 1

      if frequency_map[fruits[left]] == 0:
        del frequency_map[fruits[left]]

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len 

fruits = [0,1,2,2]
print(totalFruit(fruits))