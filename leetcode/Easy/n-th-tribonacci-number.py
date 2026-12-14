// Problem: N-th Tribonacci Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/n-th-tribonacci-number/
// Solved on: 2026-12-14T10:15:17.808Z

class Solution:
    def tribonacci(self, n: int) -> int:

        if n == 0:
            return 0

        if n <= 2:
            return 1

        dp = [0] * (n + 1)

        dp[0] = 0
        dp[1] = 1
        dp[2] = dp[0] + dp[1]

        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]

        return dp[n]
        