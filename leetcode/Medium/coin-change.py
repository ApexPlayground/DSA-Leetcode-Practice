// Problem: Coin Change
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/coin-change/
// Solved on: 2026-12-21T11:17:54.673Z

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        n = len(coins)
        dp = [float('inf')] * (amount + 1)

        dp[0] = 0

        for amount in range(1, amount + 1):
            for coin in coins:
                if amount - coin >= 0:
                    dp[amount] = min(dp[amount], 1 + dp[amount - coin])
        
        return dp[amount] if dp[amount] != float('inf') else -1





        