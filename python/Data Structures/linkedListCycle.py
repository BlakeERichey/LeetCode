"""
Given head, the head of a linked list, 
determine if the linked list has a cycle in it.

There is a cycle in a linked list if there is some node in the 
list that can be reached again by continuously following the next pointer. 
Internally, pos is used to denote the index of the node that tail's next 
pointer is connected to. Note that pos is not passed as a parameter.

Return true if there is a cycle in the linked list. Otherwise, return false.
"""

def hasCycle(head: Optional[ListNode]) -> bool:
    """
        Time: O(n)
        Space: O(1)
    """
    walker = head
    runner = head
    
    while runner and runner.next and runner.next.next:
        walker = walker.next
        runner = runner.next.next
        if walker == runner: #Once in a cycle, runner and walker will eventually meet
            return True
    
    
    return False