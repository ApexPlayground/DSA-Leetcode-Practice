// Problem: Minimum Path Sum
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/minimum-path-sum/
// Solved on: 2026-12-19T12:45:48.481Z

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:

        n = len(grid)
        m = len(grid[0])

        dp = [[0] * m for _ in range(n)]

        for i in range(n):
            for j in range(m):
                if i == 0 and j == 0:
                    dp[i][j] = grid[i][j]
                
                elif i == 0:
                    dp[i][j] = grid[i][j] + dp[i][j - 1]
                
                elif j == 0:
                    dp[i][j] = grid[i][j] + dp[i - 1][j]
                
                else:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + grid[i][j]
        
        return dp[n - 1][m - 1]



        
        