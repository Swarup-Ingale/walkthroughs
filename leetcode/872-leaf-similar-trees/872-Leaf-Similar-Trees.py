# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def collect_leaves(node: TreeNode | None, leaves: list[int]) -> None:
            if not node:
                return
            if not node.left and not node.right:
                leaves.append(node.val)
                return
            collect_leaves(node.left, leaves)
            collect_leaves(node.right, leaves)

        leaves1: list[int] = []
        leaves2: list[int] = []
        collect_leaves(root1, leaves1)
        collect_leaves(root2, leaves2)
        return leaves1 == leaves2