# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfsBro(self, root: Optional[TreeNode], depth: int):
        if root == None:
            return None
        
        if depth == len(self.toReturn):
            self.toReturn.append(root.val)

        self.dfsBro(root.right, depth + 1)
        self.dfsBro(root.left, depth + 1)

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        self.toReturn = []

        self.dfsBro(root, 0)

        return self.toReturn
