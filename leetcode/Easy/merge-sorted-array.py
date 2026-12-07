// Problem: Merge Sorted Array
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/merge-sorted-array/
// Solved on: 2026-12-07T07:20:12.617Z

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p1 = m - 1
        p2 = n - 1
        ip = (m + n) - 1

        while p1 >= 0 and p2 >= 0:
            if nums1[p1] >= nums2[p2]:
                nums1[ip] = nums1[p1]
                p1 -= 1
            else:
                nums1[ip] = nums2[p2]
                p2 -= 1
            ip -= 1
        
        while p2 >= 0:
            nums1[ip] = nums2[p2]
            p2 -= 1
            ip -= 1
            




        