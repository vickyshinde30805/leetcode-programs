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
            
            # check it is a leaf node or not 
            if root.left is None and root.right is None :
                return targetSum==0


            left=dfs(root.left,targetSum)#execute for all left node then after rching leaf tracback to the 11 and  return false 
            right=dfs(root.right,targetSum)#it satr from 11 right condition satisfies the return true


            return left or right# heare false or true = True


        return dfs(root,targetSum)

            
        