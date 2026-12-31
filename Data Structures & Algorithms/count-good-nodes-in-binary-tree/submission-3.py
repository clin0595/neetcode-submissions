# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def checkNode(self, root: TreeNode, rootNumber: int):
        if root == None:
            return 0
        # print("root.val: " + str(root.val) + " rootNumber: " + str(rootNumber))
        if root.val >= rootNumber:
            # print("yup")
            self.totalGoodNodes += 1
            newRootNum = root.val if root.val > rootNumber else rootNumber
            self.checkNode(root.left, newRootNum)
            self.checkNode(root.right, newRootNum)
        else:
            self.checkNode(root.left, rootNumber)
            self.checkNode(root.right, rootNumber)


    def goodNodes(self, root: TreeNode) -> int:
        self.totalGoodNodes = 1 # count the node itself

        self.checkNode(root.left, root.val)
        self.checkNode(root.right, root.val)

        return self.totalGoodNodes



