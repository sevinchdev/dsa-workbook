"""
LeetCode 876 - Middle of the Linked List

Difficulty: Easy

Pattern:

    Slow & Fast Pointers

Time: O(n)

Space: O(1)

Key Idea:

    1.Initialize slow and fast at the head.

    2.Move slow one node at a time.

    3.Move fast two nodes at a time.

    4.When fast reaches the end, slow is at the middle.

    5.Return slow.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def middleNode(head):
  slow = head
  fast = head

  while fast and fast.next:
     slow = slow.next
     fast = fast.next.next

  return slow
     