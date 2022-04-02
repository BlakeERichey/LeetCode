"""
There is an integer array nums sorted in ascending order (with distinct values).

Prior to being passed to your function, nums is possibly 
rotated at an unknown pivot index k (1 <= k < nums.length) such that the 
resulting array is 
[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] 
(0-indexed). 
For example, [0,1,2,4,5,6,7] might be rotated at pivot index 3 and 
become [4,5,6,7,0,1,2].

Given the array nums after the possible rotation and an integer target, 
return the index of target if it is in nums, or -1 if it is not in nums.

You must write an algorithm with O(log n) runtime complexity.
"""

def search(nums: List[int], target: int) -> int:
    """
        O(logn)
        
        Improvements can be made if target is at the ends of the array
    """
    rv = -1
    
    l, r = 0, len(nums) - 1
    
    while l <= r:
        mid = int((r + l) / 2)
        mid_val = nums[mid]
        left_val  = nums[l]

        
        if mid_val == target:
            rv = mid
            break
        
        #Equal comparison to mid_val is not possible beyond - due to break
        if (left_val <= target or target < mid_val) \
            and (left_val <= target < mid_val or mid_val < left_val):
                r = mid - 1 #Search left
        else:
            l = mid + 1 #Search right
                
    return rv