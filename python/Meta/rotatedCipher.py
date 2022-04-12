"""
One simple way to encrypt a string is to "rotate" every alphanumeric character 
by a certain amount. 
Rotating a character means replacing it with another character that is a 
certain number of steps away in normal alphabetic or numerical order.
For example, if the string "Zebra-493?" is rotated 3 places, the resulting 
string is "Cheud-726?". 
Every alphabetic character is replaced with the character 3 letters higher 
(wrapping around from Z to A), and every numeric character replaced with the 
character 3 digits higher (wrapping around from 9 to 0). 
Note that the non-alphanumeric characters remain unchanged.

Given a string and a rotation factor, return an encrypted string.
"""

def rotationalCipher(input, rotation_factor):
    """
        Time: O(n)
        Space: O(1) - Result string not included. Unique characters is constant.

        Create dictionaries to trade memory for fewer unary operations
    """
    digits = (10, ord('0')) #mod, base
    lower  = (26, ord('a')) #mod, base
    upper  = (26, ord('A')) #mod, base
    
    mod_base_map = {}
    mod_base_map.update({
        i: digits for i in range(ord('0'), ord('9')+1)
    })
    mod_base_map.update({
        i: lower for i in range(ord('a'), ord('z')+1)
    })
    mod_base_map.update({
        i: upper for i in range(ord('A'), ord('Z')+1)
    })

    new_string = ''

    for char in input:
        new_char = char
        ascii_num = ord(char)
        mod_base = mod_base_map.get(ascii_num, None)
        if mod_base is not None:
          mod, base = mod_base
          offset = (ascii_num - base + rotation_factor % mod) % mod
          new_char = chr(base + offset)
        
        new_string += new_char
        
    return new_string