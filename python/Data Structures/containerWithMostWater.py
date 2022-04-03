"""
You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.

Example:
Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: In this case, the max area of water the container can contain is 
from index 1 to index 8. area = width * height; height = 7 (min(7, 8)), width = 7 (8-1)
"""


def maxArea(height: List[int]) -> int:
    """
        Time: O(n)
        Space: O(1)
    """
    l, r = 0, len(height)-1
    max_area = 0
    
    while l < r:
        w = r - l
        left_height = height[l]
        right_height = height[r]
        h = min(left_height, right_height)
        max_area = max(max_area, w * h)
        
        if right_height > left_height:
            while l<r and height[l] <= left_height:
                l += 1
        else:
            while l<r and height[r] <= right_height:
                r -= 1
    
    return max_area