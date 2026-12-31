// Problem: Capacity To Ship Packages Within D Days
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
// Solved on: 2026-12-31T07:45:13.591Z

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:

        l = max(weights)
        r = sum(weights)

        while l < r:
            mid = (l + r) // 2

            current_load = 0
            days_needed = 0

            for w in weights:
                if (current_load + w) > mid:
                    days_needed += 1
                    current_load = 0
                
                current_load += w

            # the last item
            days_needed += 1
            
            if days_needed <= days:
                r = mid
            elif days_needed > days:
                l = mid + 1

        return r
           





        