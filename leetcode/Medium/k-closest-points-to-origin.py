// Problem: K Closest Points to Origin
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/k-closest-points-to-origin/
// Solved on: 2026-12-08T06:35:14.197Z

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:

        heap = []

        for x1, y1 in points:
            dis = ((x1 - 0)**2) + ((y1 - 0)**2)

            heapq.heappush(heap, (-dis, (x1, y1)))

            if len(heap) > k:
                heapq.heappop(heap)
        
        ans_arr = [pos for _, pos in heap ]

        return ans_arr

        