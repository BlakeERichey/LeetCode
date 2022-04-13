"""
You are given two strings s and t. 
You can select any substring of string s and rearrange the 
characters of the selected substring. 

Determine the minimum length of the substring of s such that string t is a 
substring of the selected substring.

Example:
s = "dcbefebce"
t = "fd"
output = 5 ("dcbef")
"""


def min_length_substring(s, t):
  """
    Time: O(n+m)
    Space: O(n+m)
    
    1. Find distribution of unique characters in `t`
    2. Find first window in `s` that shares at least the 
       quanity of each unique character of `t`
    3. When a new character is encountered in `s`, if it is the same
       as the first character of the window, reduce the window size
       until doing so would not meet or exceed the distribution of `t` 
       characters anymore
  """
  d_t = {} #distribution of letters in t
  for letter in t:
    d_t[letter] = d_t.get(letter, 0) + 1
  
  #Find first valid window with distribution of the windows characters in common with `t`
  #equal to or exceeding the quantity in `d_t`
  queue = [] #indices of `s` corresponding to letters that are in both `s` and `t`
  count = 0 #number of unique characters in the distribution accounted for in the window
  d_window = {} #distribution of unique characters of t in between `l` and `r` indices
  for r in range(len(s)):
    r_char = s[r]
    
    if r_char in d_t:
      queue.append(r)
      d_window[r_char] = d_window.get(r_char, 0) + 1
    
      if d_window[r_char] <= d_t[r_char]:
        count += 1
    
    if count == len(t):
      break
  
  if count != len(t):
    min_window = -1
  else:
    
    #continue finding valid windows keeping track of smallest window
    l = queue.pop(0)
    min_window = r - l + 1
    for r in range(r+1, len(s)):
      r_char = s[r]
      if r_char in d_t:
        queue.append(r)
        d_window[r_char] = d_window.get(r_char, 0) + 1

        l_char = s[l]
        #at worse case will cause for loop to be O(2n) - all characters in `s` are the same
        while d_window[l_char] > d_t[l_char]:
          d_window[l_char] -= 1
          l = queue.pop(0)
          l_char = s[l]

        min_window = min(min_window, r-l+1)
    
  return min_window