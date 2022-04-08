"""
Given an array of intervals intervals where intervals[i] = [starti, endi], 
return the minimum number of intervals you need to remove to make the 
rest of the intervals non-overlapping.
"""


def eraseOverlapIntervals(intervals: List[List[int]]) -> int:
    """
        Time: O(nlogn)
        Space: O(n) - O(1) if sorted in place
    """
    intervals = sorted(intervals, key=lambda x: x[1])
    
    count = 0
    prev_interval = intervals[0]
    for i in range(1, len(intervals)):
        interval = intervals[i]
        start, _ = interval
        
        if start < prev_interval[1]:
            count += 1
        else:
            prev_interval = interval
    
    return count