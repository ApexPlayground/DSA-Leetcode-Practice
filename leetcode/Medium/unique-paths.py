// Problem: Unique Paths
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/unique-paths/
// Solved on: 2026-12-14T15:35:53.117Z

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m == 1 or n == 1:
            return 1
            
        dp = [[0] * n for _ in range(m)]

        row = len(dp)
        col = len(dp[1])

        for i in range(row):
            for j in range(col):
                if i == 0 or j == 0:
                    dp[i][j] = 1
        
        for i in range(1, row):
            for j in range(1, col):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        
        return dp[m - 1][n - 1]
        