# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        self.res=0
        self.good(root,root.val)
        return self.res
    def good(self,node,max_val):
        if not node:
            return 0
        if node.val>=max_val:
            max_val=max(max_val,node.val)
            self.res+=1
        self.good(node.left,max_val)
        self.good(node.right,max_val)