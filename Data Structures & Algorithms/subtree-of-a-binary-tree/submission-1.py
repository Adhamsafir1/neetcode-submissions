class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True

        def is_same_tree(node1: Optional[TreeNode], node2: Optional[TreeNode]) -> bool:
            if not node1 and not node2:
                return True
            if not node1 or not node2:
                return False
            if node1.val != node2.val:
                return False
            return is_same_tree(node1.left, node2.left) and is_same_tree(node1.right, node2.right)

        def rec(node1: Optional[TreeNode]) -> bool:
            if not node1:
                return False
            if node1.val == subRoot.val and is_same_tree(node1, subRoot):
                return True
            return rec(node1.left) or rec(node1.right)

        return rec(root)