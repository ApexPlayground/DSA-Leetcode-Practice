// Problem: Check If String Is a Prefix of Array
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
// Solved on: 2026-12-19T14:16:44.304Z

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        l = 0
        r = 0

        for word in words:
            r += len(word)
            
            if s[l : r] != word:
                return False
            
            if r == len(s):
                return True
            
            l = r
        return False 
        


        