// Problem: Car Pooling
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/car-pooling/
// Solved on: 2026-12-29T11:40:06.414Z

class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:

        trips.sort(key=lambda x: x[1])

        car = []

        for i in range(len(trips)):
            passenger = trips[i][0]
            start = trips[i][1]
            end = trips[i][2]

            # check for completed trips 
            while car and start >= car[0][0]:
                complete = heapq.heappop(car)
                capacity += complete[1]

            if capacity < passenger:
                return False
            
            heapq.heappush(car, (end, passenger))
            capacity -= passenger

        return True



                
        