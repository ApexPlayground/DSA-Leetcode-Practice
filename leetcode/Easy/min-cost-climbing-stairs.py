// Problem: Min Cost Climbing Stairs
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/min-cost-climbing-stairs/
// Solved on: 2026-12-19T11:10:11.657Z

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:

        n = len(cost)
        cost = cost + [0]
       

        dp = [0] * (n + 1)

        dp[0] = cost[0]
        dp[1] = cost[1]

        for i in range(2, n + 1):
           dp[i] = cost[i] + min(dp[i - 1], dp[i - 2])
        
        return dp[n]
        