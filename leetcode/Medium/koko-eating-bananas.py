// Problem: Koko Eating Bananas
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/koko-eating-bananas/
// Solved on: 2026-12-07T10:41:49.684Z

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)

       

        while l < r:
            eating_speed = (l + r) // 2

            time = 0
            for pile in piles:
                time += math.ceil(pile / eating_speed)
            
            if time > h:
                l = eating_speed + 1
            else:
                r = eating_speed
        
        return r
        
