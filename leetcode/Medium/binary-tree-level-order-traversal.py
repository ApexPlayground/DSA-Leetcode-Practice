// Problem: Binary Tree Level Order Traversal
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/binary-tree-level-order-traversal/
// Solved on: 2026-12-08T09:47:00.822Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:

        res = []

        if not root:
            return res
            
        queue = collections.deque([root])

        while queue:
            lvl_size = len(queue)
            lvl = []


            for _ in range(lvl_size):
                node = queue.popleft()

                lvl.append(node.val)

                if node.left:
                    queue.append(node.left)
                
                if node.right:
                    queue.append(node.right)

            res.append(lvl)
        return res


        