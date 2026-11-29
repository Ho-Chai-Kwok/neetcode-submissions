# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        stack = [root]
        while stack:
            tree1 = stack.pop()
            if subRoot.val != tree1.val:
                if tree1.left:
                    stack.append(tree1.left)
                if tree1.right:
                    stack.append(tree1.right)
                continue
            if self.isSametree(tree1, subRoot):
                return True
            else:
                if tree1.left:
                    stack.append(tree1.left)
                if tree1.right:
                    stack.append(tree1.right)
        return False
                
            



    def isSametree(self,tree1,tree2):
        stack = [(tree1,tree2)]
        while stack:
            node1, node2 = stack.pop()
            if not node1 and not node2:
                continue
            if not node1 or not node2 or node1.val != node2.val:
                return False
            stack.append([node1.left,node2.left])
            stack.append([node1.right, node2.right])
        return True
        