// Problem: Capacity To Ship Packages Within D Days
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
// Solved on: 2026-12-31T07:39:05.300Z

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:

        l = max(weights)
        r = sum(weights)

        while l < r:
            mid = (l + r) // 2

            current_load = 0
            days_needed = 0

            for i, w in enumerate(weights):
                current_load += w

                if i < len(weights) - 1:
                    if (current_load + weights[i + 1]) > mid:
                        days_needed += 1
                        current_load = 0

            # the last item
            days_needed += 1
            
            if days_needed <= days:
                r = mid
            elif days_needed > days:
                l = mid + 1

        return r
           





        