# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root==None:
            return []
        
        queue=deque([root])
        res=[]
        while len(queue)>0:
            level=[]
            for i in range(len(queue)):
                e=queue.popleft()
                level.append(e.val)
                if e.left is not None:
                    queue.append(e.left)
                if e.right != None:
                    queue.append(e.right)
            
            res.append(level)
        return res
        
                

        