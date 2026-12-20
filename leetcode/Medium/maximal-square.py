// Problem: Maximal Square
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/maximal-square/
// Solved on: 2026-12-20T09:49:19.931Z

class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:

        row = len(matrix)
        col = len(matrix[0])

        best = 0

        dp = [[0] * col for _ in range(row)]

        for i in range(row):
            for j in range(col):
                if i == "0" or j == "0":
                    dp[i][j] = matrix[i][j]
                
                else:
                    if matrix[i][j] == "1":
                        dp[i][j] = 1 + min(dp[i - 1][j], dp[i - 1][j - 1], dp[i][j - 1])
                        best = max(best, dp[i][j])
        
        return best ** 2

                
        