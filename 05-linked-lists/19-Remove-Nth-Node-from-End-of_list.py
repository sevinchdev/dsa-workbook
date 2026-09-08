"""
LeetCode 19 - Remove Nth Node From End of List

Difficulty: Medium

Pattern:

    Two Pointers (Fixed Gap)

Time: O(n)

Space: O(1)

Key Idea:

    1. Create a dummy node pointing to head, so removing
       the head itself needs no special case.

    2. Initialize slow and fast at dummy.

    3. Move fast n+1 steps ahead, opening a gap of n nodes
       between slow and fast.

    4. Move slow and fast forward together, one step at a
       time, until fast reaches the end (None).

    5. slow now sits at the node just before the one to
       remove. Skip the target node: slow.next = slow.next.next.

    6. Return dummy.next.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def removeNthFromEnd(head, n):
    dummy = ListNode(0)
    dummy.next = head
    slow = fast = dummy

    for _ in range(n+1):
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

n = 2

removeNthFromEnd(head, n)

def traverse(head):
    current = head

    while current:
        print(current.val)
        current = current.next

traverse(head)