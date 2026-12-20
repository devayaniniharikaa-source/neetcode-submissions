# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return None
        self.count=0
        self.depth(root,k)
        return self.res
    def depth(self,node: Optional[TreeNode], k: int):
        if not node:
            return None
        self.depth(node.left,k)
        self.count+=1
        if self.count==k:
            self.res=node.val
            return
        self.depth(node.right,k)