// Problem: Longest Palindromic Substring
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-palindromic-substring/
// Solved on: 2026-12-21T11:54:50.138Z

class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        n = len(s)
        dp = [[False] * n for _ in range(n)]

        best_i = 0
        best_j = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and ((j - i <= 2) or (dp[i + 1][j - 1])):
                    dp[i][j] = True
                    if (j - i + 1) > (best_j - best_i + 1):
                        best_i = i
                        best_j = j

        return s[best_i: best_j + 1]