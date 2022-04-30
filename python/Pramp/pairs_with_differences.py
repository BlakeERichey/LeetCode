"""
Pairs with Specific Difference
Given an array arr of distinct integers and a nonnegative integer k, 
write a function findPairsWithGivenDifference that returns an array of all pairs 
[x,y] in arr, such that x - y = k. If no such pairs exist, return an empty array.

Note: the order of the pairs in the output array should maintain the order of 
the y element in the original array.
"""


def find_pairs_with_given_difference(arr, k):
    """
        Time: O(2n)
        Space: O(2n)
    """
    vals = set(arr)
    
    res = []
    for val in arr:
        if k + val in vals:
            res.append([k+val, val])
        
    return res