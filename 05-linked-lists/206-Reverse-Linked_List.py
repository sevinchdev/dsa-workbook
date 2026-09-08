"""
LeetCode 206 - Reverse Linked List

Difficulty: Easy

Pattern:

    Pointer Reversal (Previous / Current / Next)

Time: O(n)

Space: O(1)

Key Idea:

    1.Save current.next before changing the link.

    2.Reverse current.next to point to previous.

    3.Move previous and current forward.

    4.When current becomes None, previous is the new head.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverseList(head):
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous



    