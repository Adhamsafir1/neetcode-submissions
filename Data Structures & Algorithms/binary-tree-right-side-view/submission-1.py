# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        q = deque()
        q.append(root)
        ans = []
        while q:
            n = len(q)
            temp = []
            for i in range(n):
                node = q.popleft()
                if node.left:q.append(node.left)
                if node.right:q.append(node.right)
                temp.append(node.val)
            ans.append(temp)
        res = []
        for i in ans:
            res.append(i[-1])
        return res