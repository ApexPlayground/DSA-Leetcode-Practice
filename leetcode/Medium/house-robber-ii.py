// Problem: House Robber II
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/house-robber-ii/
// Solved on: 2026-12-14T12:11:28.123Z

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[-1]
        
        if n == 2:
            return max(nums[0], nums[1])
        
        if n == 3:
            return max(nums[0], nums[1], nums[2])

        def helper(nums):
            sliced_n = len(nums)
            dp = [0] * sliced_n
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])

            for i in range(2, sliced_n):
                option1 = nums[i] + dp[i - 2]
                option2 = dp[i - 1]

                dp[i] = max(option1, option2)
            
            return dp[-1]

        approach1 = helper(nums[1:])
        approach2 = helper(nums[:-1])

        return max(approach1, approach2)

