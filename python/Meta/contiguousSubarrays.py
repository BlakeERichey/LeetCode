"""
You are given an array arr of N integers. 
For each index i, you are required to determine the number of 
contiguous subarrays that fulfill the following conditions:
* The value at index i must be the maximum element in the contiguous subarrays  
* These contiguous subarrays must either start from or end on index i.  

Example: 
arr = [3, 4, 1, 6, 2]
output = [1, 3, 1, 5, 1]

Explanation:
For index 0 - [3] is the only contiguous subarray that starts (or ends) with 3, and the maximum value in this subarray is 3.
For index 1 - [4], [3, 4], [4, 1]
For index 2 - [1]
For index 3 - [6], [6, 2], [1, 6], [4, 1, 6], [3, 4, 1, 6]
For index 4 - [2]
"""

def count_subarrays(arr):
  """
    Time: O(3n)
    Space: O(3n)
    
    Count number of valid indices with i as ending index
    Count number of valid indices with i as starting index
    Add 1 to this sum for that element being the 
    only element in the subarray
    
    Use stack to keep track of candidates for prev indices with higher value
  """
  counts = [1 for _ in range(len(arr))] #each index has a valid subarray [arr[i]]
  l_stack = [] #(value, i) pairs keeping order of maximum values to the left of current index
  r_stack = [] #(value, i) pairs keeping order of maximum values to the right of current index
  
  #O(n)
  for i, left in enumerate(arr):
    r_i = len(arr) - 1 - i
    right = arr[r_i]
    
    #adds O(n) to outer loop - looks at each increase in index 
    #at most once through all outer loops
    while len(l_stack) and l_stack[-1][0] < left:
      l_stack.pop()
    
    #adds O(n) to outer loop - looks at each increase in index 
    #at most once through all outer loops
    while len(r_stack) and r_stack[-1][0] < right:
      r_stack.pop()
    
    counts[i] += (i - l_stack[-1][1] - 1) if len(l_stack) else i
    counts[r_i] += (r_stack[-1][1] - r_i - 1) if len(r_stack) else i #max delta = i
    
    l_stack.append((left, i))
    r_stack.append((right, r_i))
    
  return counts