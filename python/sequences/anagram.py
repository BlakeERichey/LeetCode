"""
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An Anagram is a word or phrase formed by rearranging the letters of a 
different word or phrase, typically using all the original letters exactly once.
"""

def isAnagram(self, s: str, t: str) -> bool:
    """
        Time: O(n)
        Space: O(n) - Number of unique characters in both strings
    """
    if len(s) != len(t):
        return False
    
    dist = {} #char: difference of occurences between `s` and `t`
    
    for i in range(len(s)):
        #add 1 to occurences when seen in s
        char = s[i]
        dist[char] = dist.get(char, 0) + 1
        
        #subtract 1 from occurences when seen in t
        char = t[i]
        dist[char] = dist.get(char, 0) - 1
    
    #all values in dist.values() should == 0 if `t` is an anagram of `s`
    return not any(dist.values()) #if any value != 0, not anagram