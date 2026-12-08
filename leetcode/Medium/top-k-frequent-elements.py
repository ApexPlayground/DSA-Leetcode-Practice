// Problem: Top K Frequent Elements
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/top-k-frequent-elements/
// Solved on: 2026-12-08T06:03:12.257Z

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        freq = Counter(nums)

        freq_arr = [(val, key) for key, val in freq.items()]
        heap = []

        for item in freq_arr:
            heapq.heappush(heap, item)

            if len(heap) > k:
                heapq.heappop(heap)
        
        res = [ans for _, ans  in heap]

        return res


       