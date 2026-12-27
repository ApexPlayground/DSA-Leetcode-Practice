// Problem: Longest Substring Without Repeating Characters
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-substring-without-repeating-characters/
// Solved on: 2026-12-27T09:56:58.236Z

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        best = 0

        seen = set()

        for r in range(len(s)):
            
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
                
            best = max(best, r - l + 1)
            seen.add(s[r])
        
        return best

        