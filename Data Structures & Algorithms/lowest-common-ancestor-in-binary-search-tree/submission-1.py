class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        low = min(p.val, q.val)
        high = max(p.val, q.val)

        def dfs(node: Optional[TreeNode]) -> Optional[TreeNode]:
            if not node:
                return None
            if high < node.val:
                return dfs(node.left)
            if low > node.val:
                return dfs(node.right)
            return node

        return dfs(root)