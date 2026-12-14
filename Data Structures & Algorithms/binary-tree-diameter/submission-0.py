# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # base case 
        if not root: 
            return 0 
        mleft = self.maxLen(root.left)
        mright = self.maxLen(root.right)
        res = mleft + mright

        sub = max(self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))
        return max(res, sub)

    def maxLen(self,node): 
        if not node: 
            return 0 
        
        return 1 + max(self.maxLen(node.left), self.maxLen(node.right))