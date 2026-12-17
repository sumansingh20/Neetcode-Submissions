class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return 0, 0

            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)

            rob_cur = node.val + left_skip + right_skip
            skip_cur = max(left_rob, left_skip) + max(right_rob, right_skip)
            return rob_cur, skip_cur

        rob_root, skip_root = dfs(root)
        return max(rob_root, skip_root)