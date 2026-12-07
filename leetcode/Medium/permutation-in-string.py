// Problem: Permutation in String
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/permutation-in-string/
// Solved on: 2026-12-07T11:25:00.567Z

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freq = Counter(s1)
        s2_Counter = {}

        l = 0

        for r in range(len(s2)):
            s2_Counter[s2[r]] = s2_Counter.get(s2[r], 0) + 1

            if (r - l + 1) == len(s1):
                if s1_freq == s2_Counter:
                    return True
                else:
                    s2_Counter[s2[l]] -= 1
                    if s2_Counter[s2[l]] == 0:
                        del s2_Counter[s2[l]]
                    
                    l += 1
        
        return False



        