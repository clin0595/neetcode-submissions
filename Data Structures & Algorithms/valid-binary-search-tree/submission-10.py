# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def valid(self, root: Optional[Treenode], lowerValue: int, greaterValue: int) -> bool:
        if root == None:
            return True
        if lowerValue != None and root.val <= lowerValue:
            return False
        if greaterValue != None and root.val >= greaterValue:
            return False
        return self.valid(root.left, lowerValue, root.val) and self.valid(root.right, root.val, greaterValue)
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.valid(root, None, None)