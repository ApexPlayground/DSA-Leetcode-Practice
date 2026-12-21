// Problem: Longest Palindromic Substring
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-palindromic-substring/
// Solved on: 2026-12-21T11:57:18.411Z

class Solution:
    def longestPalindrome(self, s: str) -> str:

        dp = [[False] * len(s) for _ in range(len(s))]
        start = 0
        end = 0

        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):

                if s[i] == s[j] and ((j - i + 1) <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True

                    if (j - i + 1) > (end - start + 1):
                        start = i
                        end = j
        
        return s[start : end + 1]


        