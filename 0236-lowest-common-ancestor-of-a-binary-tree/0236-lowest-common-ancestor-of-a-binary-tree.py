# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def lca(root,p,q):
            #check the tree is empty
            if not root:
                return None
            #check the root is the ancestor or not
            if root==p or root==q:
                return root
            #check left side of the rooo p is found or not
            left=lca(root.left,p,q)
            #check the right side of thr root q is found or not
            right=lca(root.right,p,q)

            #check the somthing found bothe left and right side of the root and return root
            if left and right:
                return root
            
            return left if left else right
        return lca(root,p,q)
        

            
