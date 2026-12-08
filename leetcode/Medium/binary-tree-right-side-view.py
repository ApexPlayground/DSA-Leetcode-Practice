// Problem: Binary Tree Right Side View
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/binary-tree-right-side-view/
// Solved on: 2026-12-08T13:06:44.941Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:

        res = []

        if not root:
            return res
        queue = collections.deque([root])
        

        while queue:

            size = len(queue)
            res.append(queue[-1].val)

            for _ in range(size):

                node = queue.popleft()

                if node.left:
                    queue.append(node.left)
                
                if node.right:
                    queue.append(node.right)
        return res
        