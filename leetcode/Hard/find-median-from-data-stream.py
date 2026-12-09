// Problem: Find Median from Data Stream
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-median-from-data-stream/
// Solved on: 2026-12-09T16:36:13.887Z

class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []


    def addNum(self, num: int) -> None:
        if not self.max_heap or num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        
        if len(self.max_heap) > (len(self.min_heap) + 1):
            val = heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, -val)
        elif len(self.min_heap) > (len(self.max_heap) + 1):
            val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -val)



    def findMedian(self) -> float:
        n = len(self.min_heap)
        m = len(self.max_heap)

        if m == n:
            return (self.min_heap[0] + -self.max_heap[0]) /2

        elif n > m:
            return self.min_heap[0]
        else:
            return -self.max_heap[0]

        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()