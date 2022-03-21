"""
Given an integer array nums, return an array answer such that answer[i] is 
equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to 
fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and 
without using the division operation.

Contraints:
len(nums) >= 2
"""


def product_except_self(self, nums: List[int]) -> List[int]:
    """
        Time: O(n)
        Space: O(1) - excluding result array
    """
    res = []
    
    #accumulate products going right
    acc = 1
    for i, val in enumerate(nums):
        acc *= val
        res.append(acc)
    
    #accumulate products going left; reassign res[i] to left of i acc * right of i acc
    acc = 1
    for i in range(len(nums)-1, 0, -1): #exclude i==0
        res[i] = acc * res[i-1]
        acc *= nums[i]
    
    res[0] = acc
    
    return res