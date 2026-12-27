# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if root==None:
            return TreeNode(val)
        curr=root

        while True:
            if val<curr.val:
                if curr.left==None:
                    curr.left=TreeNode(val)
                    break
                curr=curr.left
             
            else:
                if curr.right==None:
                    curr.right=TreeNode(val)
                    break
                curr=curr.right
        return root

            
