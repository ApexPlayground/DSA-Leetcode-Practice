// Problem: Search a 2D Matrix
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/search-a-2d-matrix/
// Solved on: 2026-12-07T13:03:11.745Z

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        def binary_search(arr: list, val: int):
            l = 0
            r = len(arr) - 1

            while l <= r:
                mid = (l + r) // 2

                if arr[mid] == val:
                    return True
                elif arr[mid] < val:
                    l = mid + 1
                else:
                    r = mid - 1
            
            return False
        
        l = 0
        r = len(matrix) - 1

        while l <= r:

            mid = (l + r) // 2

            curr_search = matrix[mid]

            if curr_search[0] <= target <= curr_search[-1]:
                return binary_search(curr_search, target)
            
            if target > curr_search[-1]:
                l = mid + 1
            elif target < curr_search[0]:
                r = mid - 1
        return False
        

        