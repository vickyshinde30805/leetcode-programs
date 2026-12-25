# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def preorder(self,root,ans):
        
        if root==None:
            ans.append(None)
            return 
        ans.append(root.val)
        self.preorder(root.left,ans)
        self.preorder(root.right,ans)


    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        

        s1=[]
        s2=[]

        self.preorder(p,s1)
        self.preorder(q,s2)
        return s1==s2
        

        
        

            

        
        