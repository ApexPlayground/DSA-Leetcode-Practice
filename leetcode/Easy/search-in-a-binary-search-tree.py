// Problem: Search in a Binary Search Tree
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/search-in-a-binary-search-tree/
// Solved on: 2026-12-10T05:25:52.888Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:

        def dfs(node):
            if not node:
                return None
            
            if node.val == val:
                return node
            
            if val < node.val:
                return dfs(node.left)
            else:
                return dfs(node.right)
        
        return dfs(root)
        