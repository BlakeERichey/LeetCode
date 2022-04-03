"""
Suppose an array of length n sorted in ascending order is 
rotated between 1 and n times. For example, the array 
nums = [0,1,2,4,5,6,7] might become:

[4,5,6,7,0,1,2] if it was rotated 4 times.
[0,1,2,4,5,6,7] if it was rotated 7 times.
Notice that rotating an array [a[0], a[1], a[2], ..., a[n-1]] 
1 time results in the array [a[n-1], a[0], a[1], a[2], ..., a[n-2]].

Given the sorted rotated array nums of unique elements, 
return the minimum element of this array.

You must write an algorithm that runs in O(log n) time.
"""

def findMin(nums: List[int]) -> int:
    """
        Time: O(logn)
        Space: O(1)
    """
    l, r = 0, len(nums) - 1
    
    while r > l + 1:
        mid = int((l+r) / 2)
        
        left_val  = nums[l]
        right_val = nums[r]
        mid_val   = nums[mid]
        
        if left_val >= mid_val:
            if right_val > mid_val:
                r = mid #search left
            else:
                l = mid #search right
        else:
            if right_val < mid_val:
                l = mid #search right
            else:
                r = mid #search left
    
    return min(nums[l], nums[r])