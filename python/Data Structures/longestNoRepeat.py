"""
Given a string s, find the length of the longest substring without repeating characters.
"""

def lengthOfLongestSubstring(s: str) -> int:
    """
        Time: O(n)
        Space: O(1) - O(m) where m is number of unique characters
    """
    l = max_length = 0
    inv = {} #val: most recent index
    
    for r in range(len(s)):
        r_char = s[r]
        
        if r_char in inv and l <= inv[r_char]:
            l = inv[r_char] + 1
        else:
            max_length = max(max_length, r - l + 1)
        
        inv[r_char] = r
    
    return max_length