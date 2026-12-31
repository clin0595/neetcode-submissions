# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def addToList(self, root: Optional[TreeNode]):
        if root == None:
            return
        
        self.nodeList.append(root.val)
        self.addToList(root.left)
        self.addToList(root.right)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.nodeList = []

        self.addToList(root.left)
        self.nodeList.append(root.val)
        self.nodeList = sorted(self.nodeList)

        if len(self.nodeList) >= k:
            # print("k: " + str(k))
            # print("self.nodeList: " + str(self.nodeList))
            return self.nodeList[k-1]
        else:
            self.addToList(root.right)
        
        self.nodeList = sorted(self.nodeList)
        # print("self.nodeList: " + str(self.nodeList))
        
        return self.nodeList[k-1]