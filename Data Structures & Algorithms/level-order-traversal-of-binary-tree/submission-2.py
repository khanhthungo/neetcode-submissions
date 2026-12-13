# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = deque() 
        q.append(root)

        while q: 
            n = len(q)
            level = []
            for idx in range(n): 
                el = q.popleft() 
                if el: 
                    level.append(el.val)
                    q.append(el.left)
                    q.append(el.right)
            if level: 
                res.append(level)
        return res 