# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        path=float('-inf')
        def solve(root):
            if root==None:
                return 0
            nonlocal path

            
            left=max(0,solve(root.left))
            right=max(0,solve(root.right))
            path=max(path,left+root.val+right)
            
            return root.val+max(left,right)
        solve(root)
        return path

            