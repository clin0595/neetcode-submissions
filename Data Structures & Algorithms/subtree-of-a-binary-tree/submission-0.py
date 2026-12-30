# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSameTree(self, tree1, tree2) -> bool:
        if tree1 == None and tree2 == None:
            return True
        
        if tree1 and tree2 and tree1.val == tree2.val:
            return self.isSameTree(tree1.left, tree2.left) and self.isSameTree(tree1.right, tree2.right)
        else: 
            return False

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot == None:
            return True
        if root == None and subRoot != None:
            return False

        rootCheck = self.isSameTree(root, subRoot)
        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)

        return left or right or rootCheck