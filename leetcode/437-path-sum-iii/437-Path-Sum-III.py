from collections import defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        freq: dict[int, int] = defaultdict(int)
        freq[0] = 1

        def dfs(node: TreeNode | None, curr_sum: int) -> int:
            if not node:
                return 0

            curr_sum += node.val
            paths = freq[curr_sum - targetSum]

            freq[curr_sum] += 1
            paths += dfs(node.left, curr_sum)
            paths += dfs(node.right, curr_sum)
            freq[curr_sum] -= 1

            return paths

        return dfs(root, 0)