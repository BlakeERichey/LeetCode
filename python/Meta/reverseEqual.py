"""
Given two arrays A and B of length N, determine if there is a way to make 
A equal to B by reversing any subarrays from array B any number of times.
"""

def are_they_equal(array_a, array_b):
  """
  Time:  O(n)
  Space: O(n)

  Similar to anagrams. Keep up with how many of each value occurs in 
  one array and subtract it from the other.
  End result should be all 0s
  """
  if len(array_a) != len(array_b):
    return False
  
  dist = {}
  for i in range(len(array_a)):
    val_a = array_a[i]
    val_b = array_b[i]
    
    dist[val_a] = dist.get(val_a, 0) + 1
    dist[val_b] = dist.get(val_b, 0) - 1
  
  return not any(dist.values())