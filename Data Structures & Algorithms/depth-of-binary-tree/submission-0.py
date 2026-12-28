# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        left = 1
        right = 1
        if root.left != None:
            left = 1 + self.maxDepth(root.left)
        
        if root.right != None:
            right = 1 + self.maxDepth(root.right)

        return max(left, right)