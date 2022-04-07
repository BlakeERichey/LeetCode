"""
Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:

The left subtree of a node contains only nodes with keys less than the node's key.
The right subtree of a node contains only nodes with keys greater than the node's key.
Both the left and right subtrees must also be binary search trees.
"""

def isValidBST(root: Optional[TreeNode], min=-float('inf'), max=float('inf')) -> bool:
    if root is None:
        return True
    
    return (min < root.val < max
            and isValidBST(root.left, min, root.val)
            and isValidBST(root.right, root.val, max))