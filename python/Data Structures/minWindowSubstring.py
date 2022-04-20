"""
Given two strings s and t of lengths m and n respectively, 
return the minimum window substring of s such that every character in t 
(including duplicates) is included in the window. 
If there is no such substring, return the empty string "".

The testcases will be generated such that the answer is unique.

A substring is a contiguous sequence of characters within the string.
"""

def minWindow(s: str, t: str) -> str:
    """
        Time: O(n+m) - O(2n+m) in worst case
        Space: O(n+m)
        
        Steps:
        1.  Find distribution of t (quantity of each char needed in substring) - `need`.
        2a. For each character in s, add it to a queue if that char is in t.
        2b. Reduce remaining quantity needed of that character by 1.
        2c. If that character was not in excess of the needed quantity, reduce
            remaining quantity of unaccounted for characters - `missing`
        2d. When a new character is added to the queue, remove from the front of the 
            queue, corresponding to the index of the leftmost character in `s` that 
            is also in `t`, while there is an excess of that character. 
        3.  If the leftmost and rightmost index of the queue is shorter than the current known
            smallest window and the window is valid, update the start, end indices
        
    """
    need = {} #distribution of characters still needed to make a valid window
    for char in t:
        need[char] = need.get(char, 0) + 1
    
    
    #find first valid window
    right = 0
    start, end = 0, len(s)+1 #smallest substring window indices
    q = [] #(index) queue for each char in `s` that appears in `need`
    missing = len(t) #number of characters of `t` yet to be accounted
    while right < len(s):
        r_char = s[right]
        if r_char in need:
            q.append(right)
            need[r_char] -= 1
            
            #instance of r_char accounted for, up to freq needed
            if missing and need[r_char] >= 0: 
                missing -= 1
            
            #if window is valid (contains all of t's chars)
            if not missing:
                #remove leftmost (index) of `s` from queue 
                #while there is an excess of that character
                left = q[0] #index corresponding to leftmost char in `s` where left<=right and s[left] in `t`
                l_char = s[left]
                while need[l_char] < 0: #we have excess of the leftmost character in our window
                    q.pop(0)
                    need[l_char] += 1
                    left = q[0]
                    l_char = s[left]
                
                #if new window is smaller, update
                if right - left < end - start:
                    end = right
                    start = left

        right+=1
    return '' if missing else s[start:end+1]