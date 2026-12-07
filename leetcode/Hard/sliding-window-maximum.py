// Problem: Sliding Window Maximum
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/sliding-window-maximum/
// Solved on: 2026-12-07T12:20:54.384Z

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:

        queue = deque()
        res = []
        l = 0

        for r in range(len(nums)):
            
            while queue and nums[queue[-1]] < nums[r]:
                queue.pop()
                
            queue.append(r)

            if (r - l + 1) == k:
                res.append(nums[queue[0]])
                l += 1

            if queue[0] < l:
                queue.popleft()
            
           
        return res
            
        