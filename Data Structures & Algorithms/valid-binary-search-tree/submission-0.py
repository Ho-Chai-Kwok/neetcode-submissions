# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def check (node, lower, upper):
            if not node:
                return True
            tag = False
            if  lower < node.val < upper:
                tag = True
            a = check (node.left, lower, min(upper,node.val))
            b = check (node.right, max(lower,node.val ), upper)
            return tag and a and b
        
        return check(root, float("-inf"), float("inf"))
        