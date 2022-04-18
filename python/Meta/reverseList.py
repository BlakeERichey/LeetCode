"""
Reverse Operations
You are given a singly-linked list that contains N integers. 
A subpart of the list is a contiguous set of even elements, bordered either by 
either end of the list or an odd element. 

For example, if the list is [1, 2, 8, 9, 12, 16], the subparts of the list are 
[2, 8] and [12, 16].

Then, for each subpart, the order of the elements is reversed. 
In the example, this would result in the new list, [1, 8, 2, 9, 16, 12].
The goal of this question is: given a resulting list, determine the original 
order of the elements.
"""


def reverse(head):
  """
    Time: O(n) - looks at each element exactly once
    Space: O(1) - 5 pointers used
    
    when an even node is encountered start a a `subpart`
    swap each node.next to direct it to the prev_node in the subpart
    after subpart has terminated, assign the start of the subpart to the current next_next
    assign the prev_node from the start to the current node
    
    Can potentially be cleaned up for less unary operations.
  """
  
  prev_node = None
  node = head
  subpart_prev = None
  subpart_start = None if head.data % 2 else head
  while node is not None:
    next_node = node.next
    
    if subpart_start is not None:
      node.next = prev_node
    
    if next_node and next_node.data % 2 == 0:
        if subpart_start is None:
          subpart_start = next_node
          subpart_prev = node
    elif subpart_start is not None:
      #end of subpart
      subpart_start.next = next_node
      if subpart_prev:
        subpart_prev.next = node
      else:
        head = node
      subpart_prev = None
      subpart_start = None
    
    prev_node = node
    node = next_node
  
  return head