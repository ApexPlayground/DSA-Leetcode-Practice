// Problem: Fibonacci Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/fibonacci-number/
// Solved on: 2026-12-14T09:48:49.268Z

class Solution:
    def fib(self, n: int) -> int:

        if n <= 1:
            return n
            
        arr = [0] * (n + 1)

        arr[0] = 0
        arr[1] = 1

        for i in range(2, n + 1):
            arr[i] = arr[i - 1] + arr[i - 2]

        return arr[n]
        

        print(arr)


        