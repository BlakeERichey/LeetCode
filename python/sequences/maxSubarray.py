"""
Given an integer array nums, find the contiguous subarray 
(containing at least one number) which has the largest sum and return its sum.

A subarray is a contiguous part of an array.
"""

def max_subarray(self, nums: List[int]) -> int:
    """
        Time: O(n)
        Space: O(1)
    """
    max_sum = nums[0]
    current_sum = nums[0]
    
    for val in nums[1:]:
        if current_sum < 0: #exclude subarrays with a prefix sum < 0
            current_sum = 0
        current_sum += val
            
        max_sum = max(max_sum, current_sum)
    
    return max_sum