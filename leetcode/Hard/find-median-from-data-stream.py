// Problem: Find Median from Data Stream
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-median-from-data-stream/
// Solved on: 2026-12-08T09:03:55.273Z

import heapq
class MedianFinder:

    def __init__(self):
        self.min_heap = [] # for finding minimun of large values
        self.max_heap = [] # for finding max of small values
        

    def addNum(self, num: int) -> None:
        # inserting into heaps
        if not self.max_heap or num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        
        # balancing the heap
        if len(self.max_heap) > len(self.min_heap) + 1:
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)

        elif len(self.min_heap) > len(self.max_heap) + 1:
            val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -val)

    def findMedian(self) -> float:
        n = len(self.min_heap)
        m = len(self.max_heap)

        if n == m:
            val1 = -self.max_heap[0]
            val2 = self.min_heap[0]

            return (val1 + val2) / 2
        elif n > m:
            return self.min_heap[0]
        else:
            return -self.max_heap[0]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()