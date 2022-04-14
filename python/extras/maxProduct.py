"""
Given the array of integers nums, you will choose two different indices 
i and j of that array. 

Return the maximum value of (nums[i]-1)*(nums[j]-1).
"""

def maxProduct(nums: List[int]) -> int:
    """
        Time: O(n)
        Space: O(1)
    """
    min_i = 0
    max_i = 1
    prod = lambda i, j: (nums[i] - 1) * (nums[j] - 1)
    max_prod = prod(min_i, max_i)
    
    if nums[max_i] < nums[min_i]:
        min_i, max_i = max_i, min_i
    
    i = 2
    while i < len(nums):
        val = nums[i]
        
        if val < 0:
            max_prod = max(max_prod, prod(min_i, i))
            if val < nums[min_i]:
                min_i = i
        else:
            max_prod = max(max_prod, prod(max_i, i))
            if val > nums[max_i]:
                max_i = i
        
        i += 1
    
    return max_prod