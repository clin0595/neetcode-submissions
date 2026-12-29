# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def heightTimesTwo(self, root) -> int:
        if root == None:
            return 0
        left = self.heightTimesTwo(root.left)
        right = self.heightTimesTwo(root.right)

        self.result = max(self.result, left + right)
        return 1 + max(left, right)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.result = 0
        self.heightTimesTwo(root)
        return self.result