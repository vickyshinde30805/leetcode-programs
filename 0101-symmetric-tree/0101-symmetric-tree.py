# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,left,right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        if left.val != right.val:
            return False
        a=self.solve(left.left,right.right)
        b=self.solve(left.right,right.left)

        return a and b

    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        return self.solve(root.left,root.right)
        