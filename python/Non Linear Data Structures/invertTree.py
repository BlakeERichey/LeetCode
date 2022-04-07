"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Input: root = [4,2,7,1,3,6,9]
Output: [4,7,2,9,6,3,1]
"""

def invertTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root and (root.left or root.right):
        invertTree(root.left)
        invertTree(root.right)
        tmp = root.left
        root.left = root.right
        root.right = tmp
    
    return root