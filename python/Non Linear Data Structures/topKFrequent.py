"""
Given an integer array nums and an integer k, return the k most frequent elements. 
You may return the answer in any order.
"""

def topKFrequent(nums: List[int], k: int) -> List[int]:
    """
        Time: O(n)
        Space: O(n)
        
        Bucket sort. 
        Create buckets with index equal to frequency of that number
        Traverse buckets in reverse until k numbers are found
    """
    if not len(nums):
        return []
    
    
    dist = {}
    buckets = [set() for _ in range(len(nums)+1)]
    
    for num in nums:
        freq = dist.get(num, 0)
        if freq:
            buckets[freq].remove(num)
        
        new_freq = freq + 1
        dist[num] = new_freq
        buckets[new_freq].add(num)
    
    res = []
    freq = len(nums)
    while freq and k:
        inv_map = buckets[freq]
        while len(inv_map) and k:
            res.append(inv_map.pop())
            k-=1
        
        freq-=1
    
    return res