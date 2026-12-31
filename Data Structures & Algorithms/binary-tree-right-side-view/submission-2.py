# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def exposedNodeAtDepth(self, root: Optional[TreeNode], depth):
        if root != None:
            if depth not in self.depth:
                self.toReturn.append(root.val)
                self.depth.append(depth)
            else:
                self.exposedNodeAtDepth(root.right, depth + 1)
        else:
            return 

        if root.left != None and depth not in self.depth:
            self.exposedNodeAtDepth(root.left, depth)
            self.depth.append(depth)
        
        self.exposedNodeAtDepth(root.right, depth + 1) 
        self.exposedNodeAtDepth(root.left, depth + 1)


    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # always go right, then go left
        # keep track of depth
        self.depth = []
        self.toReturn = []

        if root == None:
            return []

        self.exposedNodeAtDepth(root, 0)

        return self.toReturn
        
