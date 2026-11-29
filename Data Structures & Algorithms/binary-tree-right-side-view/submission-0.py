# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        dq = deque([root])
        result = []
        while dq:
            
            for _ in range (len(dq)-1):
                node = dq.popleft()
                if node.left:
                    dq.append(node.left)
                if node.right:
                    dq.append(node.right)
            rnode = dq.popleft()
            result.append(rnode.val)
            if rnode.left:
                dq.append(rnode.left)
            if rnode.right:
                dq.append(rnode.right)
        return result


        
        