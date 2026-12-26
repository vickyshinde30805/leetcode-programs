# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:

      

        def dfs(root,targetSum):
            
            if root==None:
                return False
            targetSum-=root.val
            

            if root.left is None and root.right is None :
                return targetSum==0


            left=dfs(root.left,targetSum)
            right=dfs(root.right,targetSum)
            return left or right


        return dfs(root,targetSum)

            
        