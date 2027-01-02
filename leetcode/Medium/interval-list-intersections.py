// Problem: Interval List Intersections
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/interval-list-intersections/
// Solved on: 2027-01-02T11:21:49.560Z

class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:

        i = 0
        j = 0

        fl = firstList
        sl = secondList

        res = []

        while i < len(fl) and j < len(sl):
            start1, end1 = fl[i]
            start2, end2 = sl[j]

            start = max(start1, start2)
            end = min(end1, end2)

            if start <= end:
                res.append([start, end])
            
            if end1 < end2:
                i += 1  
            else:
                j += 1
        
        return res
        

           

            
