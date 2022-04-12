"""
You've devised a simple encryption method for alphabetic strings that shuffles 
the characters in such a way that the resulting string is hard to quickly read, 
but is easy to convert back into the original string.

When you encrypt a string S, you start with an initially-empty resulting 
string R and append characters to it as follows:

* Append the middle character of S (if S has even length, 
  then we define the middle character as the left-most of the two central characters)
* Append the encrypted version of the substring of S that's to the left of the 
  middle character (if non-empty)
* Append the encrypted version of the substring of S that's to the right of the 
  middle character (if non-empty)

For example, to encrypt the string "abc", we first take "b", and then append the 
encrypted version of "a" (which is just "a") and the encrypted version of "c" 
(which is just "c") to get "bac".

If we encrypt "abcxcba" we'll get "xbacbca". That is, we take "x" and then 
append the encrypted version "abc" and then append the encrypted version of "cba".
"""

def helperfindEncryptedWord(s, left, right):
  if left + 1 == right:
    return s[left]
  
  res = ''
  if left != right: #substring was 2 characters long; one branch is an empty string
    mid = int((left + right-1) // 2) #revisit -1 due to right = len(s)
    res += s[mid]
    res += helperfindEncryptedWord(s, left, mid)
    res += helperfindEncryptedWord(s, mid+1, right)
  return res
    


def findEncryptedWord(s):
  return helperfindEncryptedWord(s, 0, len(s)) 