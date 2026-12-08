// Problem: Find Median from Data Stream
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-median-from-data-stream/
// Solved on: 2026-12-08T07:56:15.747Z

import heapq
from bisect import insort
class MedianFinder:

    def __init__(self):
        self.nums = []
        

    def addNum(self, num: int) -> None:
        insort(self.nums, num)
        

    def findMedian(self) -> float:
        n = len(self.nums)
        mid = n // 2

      

        if n % 2 == 0:
            return (self.nums[mid] + self.nums[mid - 1]) / 2
        else:
            return self.nums[math.floor(mid)] 

        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()