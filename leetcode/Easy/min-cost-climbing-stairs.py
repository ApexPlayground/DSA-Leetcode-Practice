// Problem: Min Cost Climbing Stairs
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/min-cost-climbing-stairs/
// Solved on: 2026-12-14T10:53:50.228Z

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        dp = [0] * (n + 1)

        cost.append(0)

        dp[0] = cost[0]
        dp[1] = min(cost[0] + cost[1], cost[1]) 

        for i in range(2, n + 1):
            dp[i] = cost[i] + min(dp[i - 1], dp[i - 2])
        
        print(dp)
        return dp[-1]

        