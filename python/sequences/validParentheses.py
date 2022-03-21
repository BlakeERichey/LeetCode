"""
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
"""

def is_valid(s: str) -> bool:
    """
        Time: O(n)
        Space: O(n)
    """
    stack = []
    pairs = {'{': '}', '[': ']', '(': ')'}
    
    i = 0
    while i < len(s):
        char = s[i]
        if char in pairs: #O(1) lookup
            stack.append(pairs[char])
        elif len(stack) == 0 or stack.pop(-1) != char:
            break
        i+=1
    
    return i == len(s) and not len(stack)