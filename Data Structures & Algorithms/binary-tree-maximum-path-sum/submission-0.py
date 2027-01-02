# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def pathSum(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0

        leftMax = self.pathSum(root.left)
        rightMax = self.pathSum(root.right)
        leftMax = max(leftMax, 0)
        rightMax = max(rightMax, 0)

        self.maxSum = max(self.maxSum, root.val + leftMax + rightMax)
        return root.val + max(leftMax, rightMax)

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0

        self.maxSum = root.val

        self.pathSum(root)

        return self.maxSum
        

