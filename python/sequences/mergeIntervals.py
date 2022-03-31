"""
Given an array of intervals where intervals[i] = [starti, endi], 
merge all overlapping intervals, and return an array 
of the non-overlapping intervals that cover all the intervals in the input.

 

Example:

Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlaps, merge them into [1,6].
"""

def merge(self, intervals: List[List[int]]) -> List[List[int]]:
    """
        Time: O(nlogn)
        Space: O(n)
    """
        
    intervals.sort(key=lambda x: x[0])
    
    merged = []
    a, b = intervals[0]
    for l, r in intervals[1:]:
        if l <= b:
            if r > b:
                b = r
        else:
            merged.append((a, b))
            a, b = l, r
    
    merged.append((a, b))
    
    return merged