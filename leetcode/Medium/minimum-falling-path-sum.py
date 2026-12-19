// Problem: Minimum Falling Path Sum
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/minimum-falling-path-sum/
// Solved on: 2026-12-19T21:07:04.748Z

class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        
        n = len(matrix)
        m = len(matrix[0])

        dp = [[0] * m for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(m):
                if i == n - 1:
                    dp[i][j] = matrix[i][j]
                else:
                    if j == 0:
                        dp[i][j] = matrix[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1])
                    elif j == m - 1:
                        dp[i][j] = matrix[i][j] + min(dp[i + 1][j], dp[i + 1][j - 1])
                    else:
                        dp[i][j] = matrix[i][j] + min(dp[i + 1][j], dp[i + 1][j - 1], dp[i + 1][j + 1])
        
        return min(dp[0])




        