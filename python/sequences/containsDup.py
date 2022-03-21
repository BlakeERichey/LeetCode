"""
  Given an integer array nums, return true if any value appears at least twice in the array, 
  and return false if every element is distinct.
"""

def contains_duplicate(nums: List[int]) -> bool:
  """
    Time: O(n)
    Space: O(n)
  """
  dup_exist = False
  hashvals = set()
  for val in nums:
    if val in hashvals:
      dup_exist = True
      break
          
    hashvals.add(val)
  
  return dup_exist