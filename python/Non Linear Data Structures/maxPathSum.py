"""
A path in a binary tree is a sequence of nodes where each pair of 
adjacent nodes in the sequence has an edge connecting them. 
A node can only appear in the sequence at most once. 
Note that the path does not need to pass through the root.

The path sum of a path is the sum of the node's values in the path.

Given the root of a binary tree, 
return the maximum path sum of any non-empty path.
"""


class Solution:
    def max_path_sum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = root.val
        self.max_sub_path_sum(root)
        
        return self.max_sum
        
    
    def max_sub_path_sum(self, root):
        l_gain=r_gain=0 #left, right
        
        if root.left:
            l_gain += max(0, self.max_sub_path_sum(root.left))
        
        if root.right:
            r_gain += max(0, self.max_sub_path_sum(root.right))
        
        self.max_sum = max(
            self.max_sum, #explored max subpath
            root.val + l_gain + r_gain #sum of longest path part of a subtree of root
        )
        
        return root.val + max(l_gain, r_gain)