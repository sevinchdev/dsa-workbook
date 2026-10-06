"""
LeetCode 2 - Add Two Numbers

Difficulty: Medium

Pattern:

    Carry Propagation + Dummy Node

Time: O(max(n, m))

Space: O(1) auxiliary
       O(max(n, m)) output

Key Idea:

    1.Initialize carry = 0.

    2.Traverse both linked lists simultaneously.

    3.Add the two digits and the carry.

    4.Store total % 10 as the result digit.

    5.Store total // 10 as the new carry.

    6.Treat missing nodes as 0.

    7.Continue while either list or carry remains.

    8.Use a dummy node to build the result list.

    9.Return dummy.next.
"""

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def addTwoNumbers(l1, l2):
    dummy = ListNode(0)
    current = dummy
    carry = 0

    while l1 or l2 or carry:
        a = l1.val if l1 else 0
        b = l2.val if l2 else 0
        total = a + b + carry
        digit = total % 10
        carry = total // 10
        current.next = ListNode(digit)
        current = current.next

        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None

    return dummy.next