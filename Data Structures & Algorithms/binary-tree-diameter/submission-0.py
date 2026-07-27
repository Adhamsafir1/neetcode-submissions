class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def check(node):
            if node is None:
                return 0

            left = check(node.left)
            right = check(node.right)

            maxi[0] = max(maxi[0], left + right)

            return 1 + max(left, right)

        maxi = [0]  
        check(root)
        return maxi[0]
