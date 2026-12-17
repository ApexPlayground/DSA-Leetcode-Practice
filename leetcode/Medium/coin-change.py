// Problem: Coin Change
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/coin-change/
// Solved on: 2026-12-17T09:19:22.666Z

class Solution:
    from functools import cache
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        @cache
        def helper(val):
            min_change = float('inf')
            if val <= 0:
                return 0
            
            for coin in coins:
                if val >= coin:
                    res = helper(val - coin)
            
                    min_change = min(min_change, res + 1)
            return min_change
        
        ans = helper(amount)
        
        return ans if ans != float('inf') else -1
            

            

            
            
        