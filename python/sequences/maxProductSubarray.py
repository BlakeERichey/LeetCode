"""
Given an integer array nums, find a contiguous non-empty subarray 
within the array that has the largest product, and return the product.

The test cases are generated so that the answer will fit in a 32-bit integer.

A subarray is a contiguous subsequence of the array.
"""

def maxProduct(self, nums: List[int]) -> int:
    """
        Time: O(n)
        Space: O(1)
    """
    res     = nums[0]
    max_pre = nums[0]
    min_pre = nums[0]
    
    for i in range(1, len(nums)):
        val = nums[i]
        if val < 0:
            #new max = val or val*min_pre
            #new min = val or val*max_pre
            max_pre, min_pre = min_pre, max_pre
        
        max_pre = max(val, val * max_pre)
        min_pre = min(val, val * min_pre)
        res = max(res, max_pre)
    
    return res