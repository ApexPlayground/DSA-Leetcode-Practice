// Problem: Climbing Stairs
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/climbing-stairs/
// Solved on: 2026-12-19T10:26:05.898Z

class Solution:
    def climbStairs(self, n: int) -> int:

        dp = [0] * (n + 1)

        dp[0] = 1
        dp[1] = 2

        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        
        return dp[n-1]
        