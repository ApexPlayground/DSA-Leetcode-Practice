// Problem: Minimum Size Subarray Sum
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/minimum-size-subarray-sum/
// Solved on: 2026-12-07T12:47:52.721Z

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        #max_val = float('inf')
        l = 0
        total_sum = 0

        best = float('inf')

        

        for r in range(len(nums)):
            total_sum += nums[r]

            while total_sum >= target:
                best = min(best, r - l + 1)
                total_sum -= nums[l]
                l += 1
        return best if best != float('inf') else 0

            

        