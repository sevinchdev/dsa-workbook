"""
LeetCode 143 - Reorder List

Difficulty: Medium

Pattern:

    Find Middle + Reverse + Merge

Time: O(n)

Space: O(1)

Key Idea:

    1.Use slow/fast pointers to find the middle.

    2.Split the list into two halves.

    3.Reverse the second half.

    4.Merge the two halves alternately.

    5.Use SAVE -> MODIFY -> MOVE whenever changing pointers.

    6.Rearrange the existing nodes instead of creating a new list.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reorderList(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    second = slow.next
    slow.next = None

    previous = None
    current = second
    while current:
      next_node = current.next
      current.next = previous
      previous = current
      current = next_node

    p1 = head
    p2 = previous

    while p1 and p2:
        next_node_p1 = p1.next
        next_node_p2 = p2.next

        p1.next = p2
        p2.next = next_node_p1

        p1 = next_node_p1
        p2 = next_node_p2

    return head