// Problem: Sum of Subarray Ranges
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/sum-of-subarray-ranges/
// Solved on: 2026-12-20T10:58:49.341Z

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            high = nums[i]
            low = nums[i]

            for j in range(i + 1, len(nums)):
                high = max(high, nums[j])
                low = min(low, nums[j])

                total += high - low
        
        return total
        