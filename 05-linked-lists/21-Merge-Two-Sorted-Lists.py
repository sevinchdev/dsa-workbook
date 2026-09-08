"""
LeetCode 21 - Merge Two Sorted Lists

Difficulty: Easy

Pattern:

    Two Pointers + Dummy Node

Time: O(m + n)

Space: O(1)

Key Idea:

    1.Use one pointer for each sorted list.

    2.Compare the two current nodes.

    3.Attach the smaller node to the merged list.

    4.Move the pointer of the selected node.

    5.Move current forward.

    6.When one list ends, attach the remaining list.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):
    dummy = ListNode(0)
    current = dummy

    while list1 and list2:
      if list1.val <= list2.val:
          current.next = list1
          list1 = list1.next
      else:
          current.next = list2
          list2 = list2.next

      current = current.next

    if list1:
        current.next = list1
    else:
        current.next = list2

    return dummy.next

    