"""
Given an array of strings strs, group the anagrams together. You can return the answer in any order.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

Constraints:
1 <= strs.length <= 104
0 <= strs[i].length <= 100
strs[i] consists of lowercase English letters.
"""

def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    """
        Time: O(n*k)
        Space: O(n)

        An alternative solution exist via sorting the letters in each word 
        instead of vectorizing
    """
    groups = {}
    BASE = ord('a')
    
    for word in strs: #O(n)
        vector = [0] * 26 #26 lowercase letters; index corresponds to frequency of letter
        for letter in word: #O(k)
            vector[ord(letter) - BASE] += 1
        
        vector = tuple(vector)
        groups.setdefault(vector, []).append(word)
    
    return groups.values()