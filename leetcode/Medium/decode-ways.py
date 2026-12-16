// Problem: Decode Ways
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/decode-ways/
// Solved on: 2026-12-16T09:35:13.393Z

class Solution:
    def numDecodings(self, s: str) -> int:

        if s[0] == "0":
            return 0
        
        n = len(s)
        dp = [0] * (n + 1)

        dp[0] = 1
        dp[1] = 1

        for i in range(2, n + 1):
            # 1 step check
            if s[i - 1] != "0":
                dp[i] += dp[i - 1]
            
            # 2 step check
            if 10 <= int(s[i - 2 : i]) <= 26:
                dp[i] += dp[i - 2]
        
        return dp[n]