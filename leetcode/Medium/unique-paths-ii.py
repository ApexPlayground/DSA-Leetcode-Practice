// Problem: Unique Paths II
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/unique-paths-ii/
// Solved on: 2026-12-19T13:50:47.896Z

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        grid = obstacleGrid
        n = len(grid)
        m = len(grid[0])

      

        dp = [[0] * m for _ in range(n)]

        for j in range(m):
            if grid[0][j] == 1:
                break
            dp[0][j] = 1
        
        for i in range(n):
            if grid[i][0] == 1:
                break
            dp[i][0] = 1

        
        for i in range(1, n):
            for j in range(1, m):
                if grid[i][j] != 1:
                    dp[i][j] = dp[i - 1][j] + dp[i][j - 1] 

        return dp[n-1][m-1]