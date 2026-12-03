# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        best = 0
        stack: list[tuple[TreeNode, int, int]] = [(root, 0, 0)]

        while stack:
            node, go_left, go_right = stack.pop()
            if go_left > best:
                best = go_left
            if go_right > best:
                best = go_right

            if node.left:
                stack.append((node.left, 1 + go_right, 0))

            if node.right:
                stack.append((node.right, 0, 1 + go_left))

        return best