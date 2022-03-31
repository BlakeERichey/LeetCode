"""
Given the head of a singly linked list, reverse the list, and return the reversed list.

Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
"""

def reverseList(head: Optional[ListNode]) -> Optional[ListNode]:
    """
        Time: O(n)
        Space: O(1)
    """
    prev_node = None
    node = head
    while node is not None:
        next_node = node.next
        node.next = prev_node
        prev_node = node
        node = next_node
    
    return prev_node #new head