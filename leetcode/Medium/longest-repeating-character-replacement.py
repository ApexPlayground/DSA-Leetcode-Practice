// Problem: Longest Repeating Character Replacement
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-repeating-character-replacement/
// Solved on: 2026-12-07T11:14:06.084Z

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        freq = {}
        l = 0

        best = 0

        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1

            while (r - l + 1) -  max(freq.values()) > k:
                freq[s[l]] -= 1
                l += 1
            
            best = max(best, (r - l + 1))
        
        return best


        