// Problem: Delete and Earn
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/delete-and-earn/
// Solved on: 2026-12-19T11:51:51.724Z

class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:

        points = [0] * (max(nums) + 1)
        
        for num in nums:
            points[num] += num

        n = len(points)
        dp = [0] * n

        dp[0] = points[0]
        dp[1] = points[1]

        for i in range(2, n):
            dp[i] = points[i] + dp[i - 2]

            if dp[i] <= dp[i - 1]:
                dp[i] = dp[i - 1]
        
        print(dp)
        return dp[-1]
        