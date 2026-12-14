# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        q = deque() 
        q.append(root)
        res = 0 
        while q: 
            n = len(q)
            for i in range(n): 
                node = q.popleft() 
                if node: 
                    if i == 0: 
                        res +=1  
                    if node.left: 
                        q.append(node.left)
                    if node.right: 
                        q.append(node.right)
        return res