// Problem: Palindromic Substrings
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/palindromic-substrings/
// Solved on: 2026-12-16T08:39:21.930Z

class Solution:
    def countSubstrings(self, s: str) -> int:

        n = len(s)
        dp = [[False] * n for _ in range(n)]

        count = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if (s[i] == s[j]) and ((j - i <= 2) or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    count += 1
        
        return count

        