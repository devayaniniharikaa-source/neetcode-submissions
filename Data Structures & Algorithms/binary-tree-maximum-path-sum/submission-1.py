# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        self.maax=root.val
        self.sum(root)
        return self.maax
    def sum(self,node):
        if not node:
            return 0
        left=max(0,self.sum(node.left))
        right=max(0,self.sum(node.right))
        summ=node.val+left+right
        self.maax=max(self.maax,summ)
        return node.val+max(left,right)
        
        