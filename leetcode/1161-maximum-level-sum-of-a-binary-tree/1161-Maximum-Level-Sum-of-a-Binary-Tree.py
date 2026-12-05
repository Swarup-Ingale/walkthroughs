from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        q: deque[TreeNode] = deque([root])
        level = 0
        best_level = 1
        max_sum = float("-inf")

        while q:
            level += 1
            level_size = len(q)
            curr_sum = 0

            for _ in range(level_size):
                node = q.popleft()
                curr_sum += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if curr_sum > max_sum:
                max_sum = curr_sum
                best_level = level

        return best_level