"""
LeetCode 141 - Linked List Cycle

Difficulty: Easy

Pattern:

    Two Pointers (Fast & Slow / Floyd's Cycle Detection)

Time: O(n)

Space: O(1)

Key Idea:

    1. Initialize slow and fast pointers both at head.

    2. Move slow one step and fast two steps at a time,
       looping while fast and fast.next are not None.

    3. If fast (or fast.next) ever becomes None, the list
       terminates normally, so there is no cycle.

    4. If slow and fast ever point to the same node, fast
       has lapped slow inside a loop, so a cycle exists.

    5. Return True as soon as they meet, or False once
       fast runs off the end.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next             

def hasCycle(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False

