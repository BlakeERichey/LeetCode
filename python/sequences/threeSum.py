"""
Given an integer array nums, 
return all the triplets [nums[i], nums[j], nums[k]] 
such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.
"""

def threeSum(self, nums: List[int]) -> List[List[int]]:
    if len(nums) <= 2:
        return []
    
    nums = sorted(nums) #O(nlogn)
    
    #O(n^2)
    res = set()
    for i in range(len(nums) - 2):
        target = -nums[i]
        
        l = i+1
        r = len(nums) - 1
        while r > l:
            two_sum = nums[l] + nums[r]
            if two_sum < target:
                l+=1
            elif two_sum > target:
                r-=1
            elif two_sum == target:
                res.add((-target, nums[l], nums[r]))
                l+=1
                r-=1
    
    return res