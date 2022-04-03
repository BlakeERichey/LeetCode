"""
You are given a string s and an integer k. 
You can choose any character of the string and change it to any other 
uppercase English character. 
You can perform this operation at most k times.

Return the length of the longest substring containing the same letter 
you can get after performing the above operations.
"""

def characterReplacement(s: str, k: int) -> int:
    """
        Time: O(n)
        Space: O(1) - O(m) where m is number of unique characters (26 uppercase)
    """
    l = maxf = 0
    dist = {}
    
    for r in range(len(s)):
        r_char = s[r]
        dist[r_char] = dist.get(r_char, 0) + 1
        maxf = max(maxf, dist[r_char])
        
        # If window is too large, shrink window by
        # Moving windows left anchor 1 to the right
        # Then remove that previous char from dist
        if r - l + 1 > maxf + k:
            l_char = s[l]
            dist[l_char] -= 1
            l += 1
        
    
    return r - l + 1