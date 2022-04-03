"""
Given the head of a linked list, 
remove the nth (1 indexed) node from the end of the list and return its head.
"""

def removeNthFromEnd(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    n_prev = head #n+1 behind node - 1 indexed
    
    node = head
    for _ in range(n):
        node = node.next
    
    if node is not None: #n = len of list
        while node.next is not None:
            node = node.next
            n_prev = n_prev.next
        
        n_prev.next = n_prev.next.next #remove (-n)-th node
    else:
        head = head.next        

    return head