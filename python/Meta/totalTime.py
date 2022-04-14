"""
Suppose we have a list of N numbers, and repeat the following operation until 
we're left with only a single number: 
Choose any two numbers and replace them with their sum. 
Moreover, we associate a penalty with each operation equal to the value of the 
new number, and call the penalty for the entire list as the sum of the 
penalties of each operation.

For example, 
given the list [1, 2, 3, 4, 5], we could choose 2 and 3 for the first operation, 
which would transform the list into [1, 5, 4, 5] and incur a penalty of 5. 
The goal in this problem is to find the highest possible penalty for a given input.
"""

def getTotalTime(arr):
  """
    Time: O(nlogn)
    Space: O(1) - in place sort, O(n) otherwise
  """
  # Write your code here
  if len(arr) <= 1:
    return 0
  
  arr = sorted(arr, reverse = True) #not in place

  i = 1
  acc = 0
  penalty = arr[0]
  while i < len(arr):
    penalty += arr[i]
    acc += penalty
    i+=1
  
  return acc