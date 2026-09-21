"""
LeetCode 142 - Linked List Cycle II

Difficulty: Medium

Pattern:

    Two Pointers (Fast & Slow / Floyd's Cycle Detection)

Time: O(n)

Space: O(1)

Key Idea:

    1. Initialize slow and fast pointers both at head.

    2. Phase 1 (detect the cycle): move slow one step and fast
       two steps at a time, looping while fast and fast.next
       are not None.

    3. If fast (or fast.next) ever becomes None, the list
       terminates normally, so there is no cycle. Return None.

    4. If slow and fast ever point to the same node, a cycle
       exists. Stop Phase 1 at that meeting point.

    5. Phase 2 (find the cycle start): reset one pointer to head
       and leave the other at the meeting point. Move both one
       step at a time.

    6. The two pointers meet exactly at the node where the cycle
       begins. Return that node.

    Why it works:

        Let a = distance from head to cycle start,
        b = distance from cycle start to the meeting point,
        c = remaining cycle length back to the start.

        At the meeting point, slow has traveled a + b and fast
        has traveled 2(a + b). Fast has also done extra full
        laps, so 2(a + b) = a + b + k(b + c), which gives
        a + b = k(b + c), so a = (k - 1)(b + c) + c.

        Walking a steps from head lands on the cycle start, and
        walking a steps from the meeting point also lands on the
        cycle start (c steps to reach it, plus full laps).
"""
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next      

def detectCycle(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            slow = head

            while slow != fast:
                slow = slow.next
                fast = fast.next

            return slow

    return None
