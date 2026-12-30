# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def height(self, root) -> int:
        if root == None:
            return 0
        left = 0
        right = 0
        if root.left != None:
            left = self.height(root.left)
        if root.right != None:
            right = self.height(root.right)

        return 1 + max(left, right)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root == None:
            return True

        left = self.height(root.left)

        right = self.height(root.right) 
        if left == right or left + 1 == right or left - 1 == right:
            return self.isBalanced(root.left) and self.isBalanced(root.right)
        return False
            
