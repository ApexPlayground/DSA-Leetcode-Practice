// Problem: Triangle
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/triangle/
// Solved on: 2026-12-19T16:48:12.375Z

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        t = triangle
        dp = [[0] * len(row) for row in triangle]

        for i in range(len(t) - 1, -1, -1):
            for j in range(len(t[i])):

                if i == len(t) - 1:
                    dp[i][j] = t[i][j]

                else:
                    dp[i][j] = t[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1])
        
        return dp[0][0]

     


        