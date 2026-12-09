# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0
        count = 0

        stack = [(root, -float('inf'))]

        while stack:
            node, max_ = stack.pop()
            if node.val >= max_:
                count += 1
                max_ = node.val
            if node.left:
                stack.append((node.left, max_))
            if node.right:
                stack.append((node.right, max_))
        return count

            
                

        