// Problem: Koko Eating Bananas
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/koko-eating-bananas/
// Solved on: 2026-12-07T10:34:48.602Z

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def eat_speed(rate):
            time = 0
            for pile in piles:
                time += math.ceil(pile / rate)
            return time 
        l = 1
        r = max(piles)

        while l <= r:
            mid = (l + r) // 2
            time_taken = eat_speed(mid)
            
            if time_taken > h:
                l = mid + 1
            else:
                r = mid - 1
            
        return l

        