# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def level(self, root: Optional[TreeNode], lvl: int):
        if root == None:
            return 

        if lvl not in self.toReturnDict:
            self.toReturnDict[lvl] = []

        self.toReturnDict[lvl].append(root.val)

        self.level(root.left, lvl + 1)
        self.level(root.right, lvl + 1)

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        toReturn = []
        self.toReturnDict = {}
        if root == None:
            return []

        if root != None:
            self.toReturnDict[0] = []
            self.toReturnDict[0].append(root.val)

        self.level(root.left, 1)
        self.level(root.right, 1)

        for i in range(len(self.toReturnDict)):
            tempList = self.toReturnDict[i]
            toReturn.append(tempList)

        return toReturn

        
