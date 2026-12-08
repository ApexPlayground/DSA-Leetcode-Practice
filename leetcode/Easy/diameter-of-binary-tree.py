// Problem: Diameter of Binary Tree
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/diameter-of-binary-tree/
// Solved on: 2026-12-08T10:00:47.865Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0
        def dfs(node):

            nonlocal diameter 

            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            diameter = max(diameter, left + right)

            return max(left , right) + 1
        
        dfs(root)
        return diameter
        